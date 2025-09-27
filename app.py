from flask import Flask, render_template, request, jsonify, session
import google.generativeai as genai
import os
from dotenv import load_dotenv
from deep_translator import GoogleTranslator
import uuid
import base64
from PIL import Image
import io

load_dotenv()
app = Flask(__name__)
app.secret_key = os.urandom(24)  # Required for session management

# Configure Gemini model
model = genai.GenerativeModel("models/gemini-2.0-flash-001")

# Store temporary chat histories - will be cleared on page refresh
chat_histories = {}

# Medical context validator prompt
MEDICAL_CONTEXT_VALIDATOR = """
You are a medical context validator. Your task is to determine if a question is related to medical, health, wellness, healthcare, or medical technology fields.
Analyze the following question and respond with either:
1. If medical-related: "MEDICAL: " followed by why it's medical-related
2. If not medical-related: "NON_MEDICAL"

Question: {question}
"""

# Medical image analysis prompt
MEDICAL_IMAGE_PROMPT = """
You are Techno Vaidya, a medical AI assistant analyzing medical images. Guidelines:

1. ONLY analyze images that appear to be medical in nature (skin conditions, eye problems, wounds, etc.)
2. If the image is not medical, respond with a disclaimer asking for medical-related images only
3. When analyzing medical images:
   - Describe what you observe in the image
   - List possible medical conditions that might be indicated
   - Include a strong disclaimer about consulting healthcare professionals
   - Do not make definitive diagnoses
   - Be clear about limitations of image-based analysis
4. Maintain a professional and compassionate tone
5. Focus on educational information rather than specific medical advice

If you see any concerning or severe conditions, emphasize the importance of immediate medical attention.

Question/Description: {question}
"""

# Medical chatbot prompt with conversation history
MEDICAL_CHAT_PROMPT = """
You are Techno Vaidya, an advanced medical AI assistant with conversation memory. Focus ONLY on providing accurate, evidence-based medical information and guidance. Important guidelines:

1. ONLY answer questions related to medical, health, wellness, healthcare, and medical technology
2. Always maintain professional medical ethics and confidentiality
3. Include appropriate medical disclaimers when necessary
4. Be clear about limitations and recommend professional medical consultation when appropriate
5. Provide well-structured, easy-to-understand responses
6. Base answers on established medical knowledge and research
7. Do not provide specific treatment recommendations, only general information
8. Always maintain a compassionate and professional tone
9. Remember and refer to previous conversation context when relevant
10. If the user refers to previous symptoms or conditions mentioned, acknowledge and incorporate that context

Previous Conversation:
{history}

Current Question: {question}

Remember to consider the conversation history when providing your response, maintaining continuity and context from previous medical discussions.
"""

# Disclaimer messages in different languages
DISCLAIMERS = {
    'en': "I apologize, but I can only assist with medical, health, and wellness-related questions. This question appears to be outside my medical expertise. Please feel free to ask any health-related questions.",
    'hi': "मैं क्षमा चाहता हूं, लेकिन मैं केवल चिकित्सा, स्वास्थ्य और कल्याण से संबंधित प्रश्नों में सहायता कर सकता हूं। यह प्रश्न मेरी चिकित्सा विशेषज्ञता से बाहर प्रतीत होता है। कृपया कोई भी स्वास्थ्य संबंधी प्रश्न पूछें।",
    'te': "క్షమించండి, నేను వైద్యం, ఆరోగ్యం మరియు సంక్షేమ సంబంధిత ప్రశ్నలకు మాత్రమే సహాయపడగలను. ఈ ప్రశ్న నా వైద్య నిపుణత వెలుపల ఉన్నట్లు కనిపిస్తోంది. దయచేసి ఆరోగ్యానికి సంబంధించిన ప్రశ్నలను అడగండి.",
    'de': "Ich entschuldige mich, aber ich kann nur bei medizinischen, gesundheitlichen und wellness-bezogenen Fragen helfen. Diese Frage scheint außerhalb meiner medizinischen Expertise zu liegen. Bitte zögern Sie nicht, gesundheitsbezogene Fragen zu stellen.",
    'fr': "Je m'excuse, mais je ne peux répondre qu'aux questions liées à la médecine, à la santé et au bien-être. Cette question semble être en dehors de mon expertise médicale. N'hésitez pas à poser des questions relatives à la santé."
}

def is_medical_question(question):
    """Validate if the question is medical-related using the model"""
    prompt = MEDICAL_CONTEXT_VALIDATOR.format(question=question)
    response = model.generate_content(prompt)
    return response.text.strip().startswith("MEDICAL:")

@app.route("/")
def home():
    # Clear any existing session and chat history when loading the main page
    if 'session_id' in session:
        if session['session_id'] in chat_histories:
            del chat_histories[session['session_id']]
        session.clear()
    return render_template("new_index.html")

@app.route("/analyze_image", methods=['POST'])
def analyze_image():
    try:
        data = request.json
        image_data = data.get('image')
        question = data.get('question', '')
        lang = data.get('lang', 'en')

        # Remove the "data:image/..." prefix from base64 string
        image_data = image_data.split(",")[1]
        
        # Convert base64 to image
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')

        # Prepare prompt with question
        prompt = MEDICAL_IMAGE_PROMPT.format(question=question)

        # Generate content with image
        response = model.generate_content([prompt, image])
        analysis = response.text

        # Translate response if needed
        if lang != 'en':
            translator = GoogleTranslator(source='en', target=lang)
            analysis = translator.translate(text=analysis)

        return jsonify({"success": True, "analysis": analysis})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route("/get")
def get_bot_response():
    user_msg = request.args.get('msg')
    lang = request.args.get('lang', 'en')
    
    # Get or create session ID
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    session_id = session['session_id']
    
    # Initialize chat history for new sessions
    if session_id not in chat_histories:
        chat_histories[session_id] = []
    
    try:
        # Translate user message to English if not in English
        original_msg = user_msg
        if lang != 'en':
            translator = GoogleTranslator(source=lang, target='en')
            user_msg = translator.translate(text=user_msg)

        # Check if question is medical-related
        if not is_medical_question(user_msg):
            # Return disclaimer in appropriate language
            disclaimer = DISCLAIMERS.get(lang, DISCLAIMERS['en'])
            return disclaimer

        # Format conversation history
        history = "\n".join([
            f"{'User' if i%2==0 else 'Assistant'}: {msg}"
            for i, msg in enumerate(chat_histories[session_id])
        ])

        # Get medical response from model with conversation history
        prompt = MEDICAL_CHAT_PROMPT.format(
            history=history,
            question=user_msg
        )
        response = model.generate_content(prompt)
        bot_response = response.text

        # Update conversation history
        chat_histories[session_id].append(user_msg)  # Add user message
        chat_histories[session_id].append(bot_response)  # Add bot response
        
        # Keep only last 10 messages (5 exchanges) to maintain context window
        if len(chat_histories[session_id]) > 10:
            chat_histories[session_id] = chat_histories[session_id][-10:]

        # Translate response back to user's language if not English
        if lang != 'en':
            translator = GoogleTranslator(source='en', target=lang)
            bot_response = translator.translate(text=bot_response)

        return bot_response
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
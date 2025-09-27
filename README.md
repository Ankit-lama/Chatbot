# Techno Vaidya - AI-Powered Healthcare Assistant

## 🌟 Overview

Techno Vaidya is an advanced AI-powered healthcare assistant that provides medical information and guidance in multiple languages. Built with Flask and powered by Google's Gemini AI, it offers a modern, interactive interface for users to get reliable health-related information.

## ✨ Features

### 🌐 Multi-Language Support

- Supports English, Hindi, Telugu, German, and French
- Real-time translation of both user inputs and AI responses
- Text-to-speech functionality in all supported languages

### 🏥 Medical Features

- AI-powered medical query responses
- Medical image analysis capability
- Context-aware conversations
- Professional medical disclaimers
- Evidence-based information

### 💻 Technical Features

- Modern responsive UI with GSAP animations
- Real-time chat interface
- Image upload and analysis
- Speech synthesis support
- Session management
- Secure data handling

## 🛠 Technology Stack

### Frontend

- HTML5, CSS3, JavaScript
- GSAP (GreenSock Animation Platform)
- Font Awesome Icons
- Google Fonts (Poppins, Audiowide)
- Web Speech API

### Backend

- Python 3.x
- Flask
- Google Generative AI (Gemini-2.0-flash-001)
- Deep Translator
- Pillow (PIL)

### APIs & Services

- Google Gemini AI API
- Web Speech Synthesis API
- Google Translator API

## 🚀 Setup & Installation

1. **Clone the Repository**

   ```bash
   git clone https://github.com/Ankit-lama/Chatbot.git
   cd bot2
   ```

2. **Set Up Virtual Environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**

   - Create a `.env` file in the root directory
   - Add your Gemini API key:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```

5. **Run the Application**
   ```bash
   python app.py
   ```

## 🎯 Project Structure

```
bot2/
├── app.py                 # Main Flask application
├── list_models.py         # Gemini models utility
├── static/
│   ├── futuristic.css    # Modern UI styles
│   ├── style.css         # Base styles
│   ├── images/           # UI assets
│   └── ai-face.mp4       # Hero section video
├── templates/
│   ├── index.html        # Main template
│   └── new_index.html    # Enhanced template
└── .env                  # Environment variables
```

## 💡 Key Features Explained

### Medical Context Validation

- Validates if queries are medical-related
- Provides appropriate disclaimers for non-medical queries
- Ensures focused medical assistance

### Image Analysis

- Processes medical images securely
- Provides detailed medical observations
- Includes appropriate medical disclaimers

### Conversation Management

- Maintains session-based chat history
- Provides context-aware responses
- Handles multi-language conversations seamlessly

### UI/UX Features

- Responsive design for all devices
- Smooth animations and transitions
- Interactive elements with hover effects
- Modern, medical-themed interface

## 🔒 Security Features

- Session-based user interaction
- Secure image handling
- API key protection
- Data sanitization
- Medical privacy considerations

## 🌍 Language Support Details

| Language | Code | Speech Support |
| -------- | ---- | -------------- |
| English  | en   | ✅             |
| Hindi    | hi   | ✅             |
| Telugu   | te   | ✅             |
| German   | de   | ✅             |
| French   | fr   | ✅             |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This AI assistant is for informational purposes only and should not replace professional medical advice. Always consult healthcare professionals for medical decisions.

---

Created by Ankit Lama | © 2025 Techno Vaidya

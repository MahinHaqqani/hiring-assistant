# 🌟 TalentScout Hiring Assistant Chatbot 🌟

## Project Overview
The TalentScout Hiring Assistant is an AI-powered chatbot designed to streamline initial candidate screening for tech roles. Built with Streamlit and a simulated LLM, it collects candidate details, generates tailored technical questions, and ensures a seamless, engaging user experience. Key features include a modern UI, GDPR-compliant data handling, sentiment analysis for empathetic responses, and adaptive question difficulty based on experience.

## Why This Stands Out
- **Attractive UI**: Custom styling with a tech-recruitment theme, progress tracker, and chatbot avatar for a polished experience.
- **Smart Features**: Sentiment analysis on answers adds empathy (e.g., “Great confidence!”), and questions adjust to experience level.
- **Privacy First**: Sensitive data (email, phone) is hashed using SHA-256, with a GDPR consent checkbox.
- **Beginner-Friendly Code**: Modular, well-documented, and easy to extend with a real LLM (e.g., GPT-4) in production.

## Installation Instructions
1. **Clone the Repository**:
   
   git clone <your-repo-url>
   cd hiring-assistant

2. **Install Dependencies:**

    Ensure Python 3.8+ is installed, then run:
    pip install streamlit textblob langdetect

3. **Run the Application:**

    streamlit run hiring_assistant.py
    Open http://localhost:8501 in your browser.
    
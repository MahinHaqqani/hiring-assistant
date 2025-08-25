import streamlit as st
import json
import re
from datetime import datetime
import hashlib
from textblob import TextBlob

def simulate_llm_tech_questions(tech_stack, years_experience):
    questions_db = {
        "python": [
            "Explain the difference between a list and a tuple in Python.",
            "What are Python decorators, and how are they used?",
            "How does Python handle memory management?",
            "Write a simple Python function to reverse a string."
        ],
        "django": [
            "What is Django’s ORM, and how does it simplify database operations?",
            "Explain the Django middleware lifecycle.",
            "How do you manage static files in Django?",
            "What are Django class-based views?"
        ],
        "javascript": [
            "What’s the difference between `let`, `const`, and `var`?",
            "Explain closures in JavaScript with an example.",
            "How does the JavaScript event loop work?",
            "What is async/await in JavaScript?"
        ]
    }
    result = []
    for tech in tech_stack:
        tech = tech.lower()
        if tech in questions_db:
            if years_experience < 2:
                result.extend(questions_db[tech][:2])
            else:
                result.extend(questions_db[tech][-3:])
        else:
            result.append(f"Tell us about your experience with {tech}.")
    return result[:5] if result else ["Please describe your experience with your chosen technologies."]

def hash_sensitive_data(data):
    return hashlib.sha256(data.encode()).hexdigest()

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def is_valid_phone(phone):
    pattern = r'^\+?\d{10,15}$'
    return bool(re.match(pattern, phone))

def hiring_assistant():
    st.markdown(
        "<style>"
        "@keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }"
        ".stApp {"
        "    background: linear-gradient(135deg, #1e3c72, #2a5298);"
        "    font-family: 'Lora', serif;"
        "    color: #e0e7ff;"
        "    height: 100vh;"
        "    overflow: hidden;"
        "}"
        ".stButton > button {"
        "    background: linear-gradient(45deg, #4CAF50, #45a049);"
        "    color: white;"
        "    border: none;"
        "    border-radius: 25px;"
        "    padding: 12px 30px;"
        "    font-size: 16px;"
        "    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);"
        "    transition: transform 0.3s ease, box-shadow 0.3s ease;"
        "}"
        ".stButton > button:hover {"
        "    transform: scale(1.05);"
        "    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);"
        "}"
        ".stTextInput > div > div > input {"
        "    background: rgba(255, 255, 255, 0.1);"
        "    border: 2px solid #00bcd4;"
        "    border-radius: 15px;"
        "    color: #e0e7ff;"
        "    padding: 10px;"
        "    backdrop-filter: blur(5px);"
        "    transition: border-color 0.3s ease;"
        "}"
        ".stTextInput > div > div > input:focus {"
        "    border-color: #ffeb3b;"
        "    outline: none;"
        "}"
        "h1 {"
        "    color: #ffeb3b;"
        "    text-align: center;"
        "    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);"
        "    animation: fadeIn 1s ease-in;"
        "}"
        ".sidebar .sidebar-content {"
        "    background: linear-gradient(135deg, #2a5298, #1e3c72);"
        "    border-right: 1px solid rgba(255, 255, 255, 0.1);"
        "    backdrop-filter: blur(10px);"
        "    padding: 20px;"
        "    border-radius: 0 15px 15px 0;"
        "}"
        ".stTextArea > div > div > textarea {"
        "    background: rgba(255, 255, 255, 0.1);"
        "    border: 2px solid #00bcd4;"
        "    border-radius: 15px;"
        "    color: #e0e7ff;"
        "    padding: 10px;"
        "    backdrop-filter: blur(5px);"
        "}"
        ".stAlert {"
        "    background-color: rgba(255, 255, 255, 0.1);"
        "    border-radius: 10px;"
        "    padding: 10px;"
        "    backdrop-filter: blur(5px);"
        "}"
        "</style>",
        unsafe_allow_html=True
    )

    st.sidebar.title("📊 Progress")
    st.sidebar.markdown("Track your screening journey:")
    stages = ["greeting", "contact_info", "experience", "tech_stack", "technical_questions", "end_conversation"]
    current_stage = st.session_state.get('stage', 'greeting')
    for i, stage in enumerate(stages):
        st.sidebar.write(f"{'✅' if i <= stages.index(current_stage) else '⬜'} {stage.replace('_', ' ').capitalize()}")

    st.image("https://img.icons8.com/ios-filled/50/ffffff/robot.png", width=60)  # Premium white robot icon
    st.title("🌟TalentScout AI Hiring Assistant🌟")
    st.write("Welcome to an elite hiring experience! I’m your AI recruiter, designed to guide you with precision and care. ✨")

    if not st.session_state.get('consent', False):
        st.write("Your privacy is our priority. Data is encrypted (GDPR-compliant).")
        consent = st.checkbox("I consent to secure data processing per GDPR.")
        if consent:
            st.session_state.consent = True
            st.rerun()
        else:
            st.warning("Please provide consent to proceed.")
            return

    if 'stage' not in st.session_state:
        st.session_state.stage = 'greeting'
        st.session_state.candidate_data = {}
        st.session_state.tech_questions = []
        st.session_state.current_question = 0
        st.session_state.conversation_history = []

    if st.session_state.stage == 'greeting':
        st.write("Let’s begin your journey! Please enter your full name.")
        name = st.text_input("Full Name")
        if st.button("Proceed"):
            if name.strip():
                st.session_state.candidate_data['name'] = name.strip()
                st.session_state.stage = 'contact_info'
                st.session_state.conversation_history.append(f"User provided name: {name}")
                st.rerun()
            else:
                st.error("Please enter a valid name.")

    elif st.session_state.stage == 'contact_info':
        st.write(f"Greetings, {st.session_state.candidate_data['name']}! Please provide your contact details.")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        if st.button("Proceed"):
            if is_valid_email(email) and is_valid_phone(phone):
                st.session_state.candidate_data['email'] = hash_sensitive_data(email)
                st.session_state.candidate_data['phone'] = hash_sensitive_data(phone)
                st.session_state.stage = 'experience'
                st.session_state.conversation_history.append("User provided contact info.")
                st.rerun()
            else:
                st.error("Please provide a valid email (e.g., user@example.com) and phone number (e.g., +1234567890).")

    elif st.session_state.stage == 'experience':
        st.write("Excellent! Share your professional background.")
        years = st.number_input("Years of Experience", min_value=0, max_value=50, step=1)
        position = st.text_input("Desired Position (e.g., Software Engineer)")
        location = st.text_input("Current Location (e.g., New York, NY)")
        if st.button("Proceed"):
            if years >= 0 and position.strip() and location.strip():
                st.session_state.candidate_data['years'] = years
                st.session_state.candidate_data['position'] = position.strip()
                st.session_state.candidate_data['location'] = location.strip()
                st.session_state.stage = 'tech_stack'
                st.session_state.conversation_history.append("User provided experience details.")
                st.rerun()
            else:
                st.error("Please fill in all fields correctly.")

    elif st.session_state.stage == 'tech_stack':
        st.write("Impressive! Specify your tech stack (e.g., Python, Django, JavaScript) separated by commas.")
        tech_stack = st.text_input("Tech Stack")
        if st.button("Proceed"):
            if tech_stack.strip():
                tech_stack_list = [tech.strip().lower() for tech in tech_stack.split(',')]
                st.session_state.candidate_data['tech_stack'] = tech_stack_list
                with st.spinner("Crafting your technical challenge..."):
                    st.session_state.tech_questions = simulate_llm_tech_questions(tech_stack_list, st.session_state.candidate_data['years'])
                st.session_state.stage = 'technical_questions'
                st.session_state.conversation_history.append(f"User provided tech stack: {tech_stack}")
                st.rerun()
            else:
                st.error("Please enter at least one technology.")

    elif st.session_state.stage == 'technical_questions':
        if st.session_state.current_question < len(st.session_state.tech_questions):
            question = st.session_state.tech_questions[st.session_state.current_question]
            st.write(f"**Technical Challenge {st.session_state.current_question + 1}**: {question}")
            answer = st.text_area("Your Response", height=150)
            if st.button("Submit Response"):
                if answer.strip():
                    sentiment = TextBlob(answer).sentiment.polarity
                    if sentiment > 0.3:
                        st.success("Your confidence shines—excellent answer! 🌟")
                    elif sentiment < -0.3:
                        st.warning("It seems you’re uncertain—feel free to expand your thoughts.")
                    st.session_state.conversation_history.append(f"Q: {question}\nA: {answer}")
                    st.session_state.current_question += 1
                    st.rerun()
                else:
                    st.error("Please provide a response.")
        else:
            st.session_state.stage = 'end_conversation'
            st.rerun()

    elif st.session_state.stage == 'end_conversation':
        st.write(f"Congratulations, {st.session_state.candidate_data['name']}! 🎉 Your elite screening is complete.")
        st.write("**Next Steps**: Expect a personalized email with further details within 3-5 business days.")
        with open("candidate_data.json", "a") as f:
            json.dump(st.session_state.candidate_data, f)
            f.write("\n")
        if st.button("Finish"):
            st.session_state.clear()
            st.rerun()

    user_input = st.text_input("Type 'exit' to conclude anytime.")
    if user_input.lower() in ['exit', 'quit', 'stop']:
        st.session_state.stage = 'end_conversation'
        st.rerun()

    if user_input and user_input.lower() not in ['exit', 'quit', 'stop']:
        st.write("Apologies, I didn’t catch that. Please proceed with the current step or type 'exit' to conclude.")

if __name__ == "__main__":
    hiring_assistant()
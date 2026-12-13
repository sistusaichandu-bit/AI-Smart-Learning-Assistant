# import streamlit as st
# import google.generativeai as genai

# genai.configure(api_key="GEMINI_API_KEY")

# model = genai.GenerativeModel("gemini-pro")

# st.title("AI Smart Learning Assistant")

# question = st.text_input("Enter your study question")

# if st.button("Ask"):
#     response = model.generate_content(question)
#     st.write(response.text)

import streamlit as st
import google.generativeai as genai

# -------------------------------
# CONFIGURE GEMINI API
# -------------------------------
API_KEY = "GEMINI_API_KEY"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-3.8-flash")

# -------------------------------
# PAGE SETTINGS
# -------------------------------
st.set_page_config(
    page_title="AI Smart Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------
# HEADER
# -------------------------------
st.title("🎓 AI Smart Learning Assistant")
st.subheader("SDG 4 - Quality Education")

st.markdown("---")

# -------------------------------
# SIDEBAR
# -------------------------------
st.sidebar.title("📚 Features")

feature = st.sidebar.selectbox(
    "Choose Feature",
    [
        "AI Tutor",
        "Study Notes Generator",
        "Quiz Generator",
        "Learning Roadmap"
    ]
)

subject = st.sidebar.selectbox(
    "Select Subject",
    [
        "Artificial Intelligence",
        "Python , Data Science and Machine Learning",
        "General Science",
        "Medical Requirements",
        "Networking",
        "Cyber Security",
        "Web Development"
    ]
)

# -------------------------------
# AI TUTOR
# -------------------------------
if feature == "AI Tutor":

    st.header("🤖 AI Tutor")

    question = st.text_area(
        "Ask any question",
        height=150
    )

    if st.button("Get Answer"):

        if question:

            prompt = f"""
            Subject: {subject}

            Explain this question in simple student-friendly language:

            {question}
            """

            response = model.generate_content(prompt)

            st.success("Answer Generated")
            st.write(response.text)

# -------------------------------
# STUDY NOTES GENERATOR
# -------------------------------
elif feature == "Study Notes Generator":

    st.header("📝 Study Notes Generator")

    topic = st.text_input("Enter Topic")

    if st.button("Generate Notes"):

        prompt = f"""
        Generate detailed study notes on:

        {topic}

        Include:
        - Definition
        - Key Concepts
        - Advantages
        - Applications
        - Summary
        """

        response = model.generate_content(prompt)

        st.success("Notes Generated")
        st.write(response.text)

# -------------------------------
# QUIZ GENERATOR
# -------------------------------
elif feature == "Quiz Generator":

    st.header("❓ Quiz Generator")

    topic = st.text_input("Enter Topic for Quiz")

    if st.button("Generate Quiz"):

        prompt = f"""
        Generate 10 multiple choice questions on:

        {topic}

        Include:
        Question
        4 Options
        Correct Answer
        """

        response = model.generate_content(prompt)

        st.success("Quiz Generated")
        st.write(response.text)

# -------------------------------
# LEARNING ROADMAP
# -------------------------------
elif feature == "Learning Roadmap":

    st.header("🛣 Learning Roadmap")

    goal = st.text_input(
        "Enter Career Goal",
        placeholder="Example: Become Data Scientist"
    )

    if st.button("Generate Roadmap"):

        prompt = f"""
        Create a step-by-step roadmap for:

        {goal}

        Include:
        - Beginner Level
        - Intermediate Level
        - Advanced Level
        - Projects
        - Free Resources
        """

        response = model.generate_content(prompt)

        st.success("Roadmap Generated")
        st.write(response.text)

# -------------------------------
# FOOTER
# -------------------------------
st.markdown("---")
st.markdown(
    "Developed for AICTE SDG Capstone Project | SDG 4: Quality Education"
)
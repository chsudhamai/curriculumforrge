import streamlit as st

# Page config
st.set_page_config(
    page_title="EduAI Platform",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .feature-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<h1 class="main-header">🎓 EduAI Platform</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">AI-Powered Education & Curriculum Design</p>', unsafe_allow_html=True)

# Introduction
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📚 Curriculum Generator")
    st.write("Create industry-aligned curricula with AI assistance. Generate comprehensive course outlines, learning objectives, and assessments in minutes.")
    if st.button("🚀 Create Curriculum", use_container_width=True):
        st.switch_page("pages/curriculum_generator.py")

with col2:
    st.markdown("### 💬 AI Chatbot")
    st.write("Get instant help with teaching strategies, curriculum design, and educational best practices from our AI assistant.")
    if st.button("💡 Ask Questions", use_container_width=True):
        st.switch_page("pages/chatbot.py")

with col3:
    st.markdown("### 🔥 Streak Tracker")
    st.write("Track student engagement and maintain learning momentum with gamified streak tracking and progress visualization.")
    if st.button("📊 View Streaks", use_container_width=True):
        st.switch_page("pages/streak_tracker.py")

st.markdown("---")

# Features section
st.markdown("## ✨ Platform Features")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="feature-box">
        <h3>🤖 AI-Powered Curriculum Design</h3>
        <ul>
            <li>Generate complete course curricula in minutes</li>
            <li>Industry-aligned skill mapping</li>
            <li>Customizable learning objectives</li>
            <li>Automatic assessment strategy creation</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-box">
        <h3>📊 Student Engagement</h3>
        <ul>
            <li>Daily streak tracking</li>
            <li>Progress visualization</li>
            <li>Motivational alerts</li>
            <li>Leaderboard support</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
        <h3>💼 Job Market Intelligence</h3>
        <ul>
            <li>Real-time job market data integration</li>
            <li>Skill-to-role mapping</li>
            <li>Salary range insights</li>
            <li>Company hiring trends</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="feature-box">
        <h3>🎯 Smart Chatbot</h3>
        <ul>
            <li>24/7 teaching assistance</li>
            <li>Curriculum optimization tips</li>
            <li>Student engagement strategies</li>
            <li>Course content recommendations</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Getting started
st.markdown("## 🚀 Getting Started")
st.markdown("""
1. **📚 Create a Curriculum**: Navigate to the Curriculum Generator to design your course
2. **💬 Ask Questions**: Use the AI Chatbot for teaching tips and curriculum advice
3. **🔥 Track Progress**: Monitor student engagement with the Streak Tracker
4. **📈 Iterate**: Use insights to continuously improve your curriculum
""")

st.markdown("---")

# Footer
st.markdown("""
<div style="text-align: center; color: #666; padding: 20px;">
    <p>Built with ❤️ using Streamlit, FastAPI, and Groq AI</p>
    <p>© 2024 EduAI Platform - Empowering Educators with AI</p>
</div>
""", unsafe_allow_html=True)

# 🎓 EduAI Platform - Complete Setup Guide

An AI-powered education platform that helps educators create industry-aligned curricula, provides career insights, engages students through chatbot assistance, and tracks learning progress with streak-based motivation.

## 📋 Table of Contents
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)

---

## ✨ Features

### 1. 📚 AI Curriculum Generator
- Generate complete course curricula in minutes
- Industry-aligned skill mapping
- Customizable learning objectives
- Automatic assessment strategy creation
- Job market intelligence integration

### 2. 💬 AI Teaching Assistant Chatbot
- 24/7 curriculum design help
- Teaching strategy recommendations
- Student engagement tips
- Career guidance insights

### 3. 🔥 Student Streak Tracker
- Daily learning streak tracking
- Leaderboard support
- Progress visualization
- Motivational milestone alerts

---

## 🛠️ Technology Stack

**Backend:**
- Python 3.9+
- FastAPI (REST API)
- Groq AI (LLM - Llama 3.1)
- Pydantic (Data validation)

**Frontend:**
- Streamlit (Web UI)
- Plotly (Visualizations)
- Requests (API calls)

**AI/ML:**
- Groq API (Llama 3.1 70B model)

---

## 📦 Prerequisites

Before you begin, make sure you have:

1. **Python 3.9 or higher** installed
   ```bash
   python --version
   ```

2. **pip** (Python package manager)
   ```bash
   pip --version
   ```

3. **Groq API Key** (Get it from: https://console.groq.com)
   - Sign up for a free account
   - Generate an API key
   - Keep it handy for the next steps

---

## 🚀 Installation

### Step 1: Navigate to Your Project Folder

Open VS Code terminal and navigate to the project:

```bash
cd eduai-platform-correct
```

### Step 2: Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

This will install:
- FastAPI
- Uvicorn
- Groq SDK
- And all other dependencies

### Step 3: Configure Environment Variables

Edit the `backend/.env` file and add your Groq API key:

```bash
# Open .env file in VS Code and replace with your actual key
GROQ_API_KEY=your_actual_groq_api_key_here
```

### Step 4: Install Frontend Dependencies

Open a new terminal (keep the first one open), then:

```bash
cd frontend
pip install -r requirements.txt
```

This will install:
- Streamlit
- Plotly
- Requests
- And other UI dependencies

---

## ▶️ Running the Application

You need to run **both** the backend and frontend simultaneously.

### Terminal 1: Start the Backend Server

```bash
cd backend
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Terminal 2: Start the Streamlit Frontend

Open a **new terminal** in VS Code:

```bash
cd frontend
streamlit run Home.py
```

You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

### Step 3: Open in Browser

1. Open your web browser (Chrome, Firefox, etc.)
2. Go to: `http://localhost:8501`
3. You should see the EduAI Platform home page! 🎉

---

## 📁 Project Structure

```
eduai-platform-correct/
│
├── backend/                      # Python FastAPI Backend
│   ├── api/                      # API Routes
│   │   ├── __init__.py
│   │   ├── curriculum.py         # Curriculum generation endpoints
│   │   ├── streaks.py            # Streak tracking endpoints
│   │   └── chatbot.py            # Chatbot endpoints
│   │
│   ├── models/                   # Data Models
│   │   ├── __init__.py
│   │   ├── database.py           # Database connection
│   │   └── streak_model.py       # Streak tracking logic
│   │
│   ├── utils/                    # Utility Functions
│   │   ├── __init__.py
│   │   ├── groq_client.py        # Groq AI integration
│   │   └── email_service.py      # Email alerts
│   │
│   ├── main.py                   # Main FastAPI application
│   ├── requirements.txt          # Python dependencies
│   └── .env                      # Environment variables
│
└── frontend/                     # Streamlit Frontend
    ├── pages/                    # Streamlit pages
    │   ├── 1_📚_Curriculum_Generator.py
    │   ├── 2_💬_Chatbot.py
    │   └── 3_🔥_Streak_Tracker.py
    │
    ├── components/               # Reusable components
    │   └── __init__.py
    │
    ├── .streamlit/               # Streamlit config
    │   └── config.toml
    │
    ├── Home.py                   # Main home page
    └── requirements.txt          # Python dependencies
```

---

## 🔌 API Documentation

Once the backend is running, you can access the interactive API docs:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Main Endpoints:

#### 1. Curriculum Generation
```
POST /api/curriculum/generate
```

**Request Body:**
```json
{
  "course_title": "Full-Stack Web Development",
  "domain": "Software Engineering",
  "learner_level": "Intermediate",
  "duration": "12 weeks",
  "learning_goals": [
    "Build production-ready applications",
    "Master React and Node.js"
  ],
  "industry_alignment": true
}
```

#### 2. Streak Tracking
```
POST /api/streaks/update
GET /api/streaks/{student_id}/{course_id}
GET /api/streaks/all/{course_id}
```

#### 3. Chatbot
```
POST /api/chatbot/chat
```

---

## 🎯 Usage Guide

### Creating a Curriculum

1. Open the app at `http://localhost:8501`
2. Click "Create Curriculum" or go to "📚 Curriculum Generator" page
3. Fill in the form:
   - Course title
   - Domain/subject
   - Learner level
   - Duration
   - Learning goals
4. Click "Generate Curriculum"
5. Wait 30-60 seconds for AI to generate
6. View and download your curriculum!

### Using the Chatbot

1. Go to "💬 Chatbot" page
2. Ask questions about:
   - Curriculum design
   - Teaching strategies
   - Student engagement
   - Industry trends
3. Get instant AI-powered responses!

### Tracking Streaks

1. Go to "🔥 Streak Tracker" page
2. Enter student details
3. Click "Update Streak" when lesson is completed
4. View leaderboard to see all students

---

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8000 is already in use
- Make sure you have Python 3.9+
- Verify Groq API key is set in `.env`

### Frontend won't start
- Check if port 8501 is already in use
- Make sure Streamlit is installed: `pip install streamlit`

### "Cannot connect to backend" error
- Make sure backend server is running on port 8000
- Check the terminal for backend errors
- Verify the API URL in frontend code

### Groq API errors
- Verify your API key is correct
- Check if you have API credits
- Try a different model (e.g., llama-3.1-8b-instant)

---

## 📧 Contact & Support

For questions or issues:
- Open an issue on GitHub
- Check the documentation
- Review the API docs at `/docs`

---

## 🎉 You're All Set!

Your EduAI Platform is now ready to use. Happy teaching! 🎓✨

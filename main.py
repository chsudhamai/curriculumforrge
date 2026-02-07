from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

# Import API routes
from api import curriculum, streaks, chatbot

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="EduAI Platform API",
    description="AI-Powered Education Platform Backend",
    version="1.0.0"
)

# Enable CORS for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(curriculum.router, prefix="/api/curriculum", tags=["Curriculum"])
app.include_router(streaks.router, prefix="/api/streaks", tags=["Streaks"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["Chatbot"])

@app.get("/")
def root():
    return {
        "message": "🎓 EduAI Platform API is running!",
        "version": "1.0.0",
        "endpoints": [
            "/api/curriculum",
            "/api/streaks",
            "/api/chatbot",
            "/health"
        ]
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "API is running smoothly!"}


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
    
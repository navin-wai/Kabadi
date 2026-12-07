
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="JARVIS API",
    description="Backend API for my personal AI assistant",
    version="1.0.0"
)

# Allow your React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "JARVIS backend is online!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

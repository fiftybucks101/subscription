
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Create the FastAPI application.
app = FastAPI(
    title="Game Hub API",
    description="Backend API for the Game Hub platform.",
    version="0.1.0",
)


# Allow the local frontend to communicate with this backend.
# We will configure production origins later.
allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Game Hub API"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "application": "Game Hub API",
    }

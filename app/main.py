from fastapi import FastAPI
from app.api.voice import router as voice_router
from app.voice.websocket import router as websocket_router

app = FastAPI()

app.include_router(voice_router)
app.include_router(websocket_router)

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from audio_utils import decode_audio
from model import predict
import os

API_KEY = os.getenv("API_KEY")

app = FastAPI(title="Voice AI Detection API")

class AudioInput(BaseModel):
    audio_base64: str
    language: str

@app.post("/detect")
def detect_voice(data: AudioInput, x_api_key: str = Header(None)):
    
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    
    audio_path = decode_audio(data.audio_base64)
    label, confidence = predict(audio_path)

    return {
        "result": label,
        "confidence": confidence,
        "language": data.language,
        "audio_file": audio_path
    }


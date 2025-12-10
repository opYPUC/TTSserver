import os

import pyttsx3
from fastapi import FastAPI
from starlette.responses import FileResponse

app = FastAPI()

tts_engine = pyttsx3.init()

@app.post("/generate-tts")
async def generate_tts(text: str):
    try:
        tts_engine.save_to_file(text,"temp/my_voice.wav")
        tts_engine.runAndWait()
        return {"filename": "my_voice.wav",
                "status": "success"}

    except:
        ...

@app.get("/audio/{filename}")
async def get_audio(filename: str):
    filepath = f"temp/{filename}"

    if os.path.exists(filepath):
        return FileResponse(filepath)


import os
import torch
import soundfile as sf

from fastapi import FastAPI, HTTPException
from starlette.responses import FileResponse

from main import tts_engine

device = torch.device('cpu')

try:
    model, example_text = torch.hub.load(
        repo_or_dir='snakers4/silero-models',
        model='silero_tts',
        language='ru',
        speaker="v5_ru",
        trust_repo=True
    )

    model.to(device)
    speakers = model.speakers

except Exception as exc:
    print(exc)
    model = None

app = FastAPI()
@app.post("/generate-tts")
async def generate_tts(text: str, speaker: str):
    if model is None:
        raise HTTPException(status_code=500, detail="TTS сервер недоступен")
    if not text or text.isspace():
        raise HTTPException(status_code=402, detail="В сообщении нет ничего полезного")
    if len(text)>1000:
        raise HTTPException(status_code=402, detail="Сообщение слишком большое")

    try:
        print(text,"  ",speaker)
        audio = model.apply_tts(text=text, speaker=speaker, sample_rate=48000)
        sf.write('temp/tts_silero.wav', audio, 48000)
        return {"filename": "tts_silero.wav",
                "status": "success"}
    except Exception as exc:
        print(exc)

@app.get("/audio/{filename}")
async def get_audio(filename: str):
    filepath = f"temp/{filename}"

    if os.path.exists(filepath):
        return FileResponse(filepath)

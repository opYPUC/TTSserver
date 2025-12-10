import torch
import soundfile as sf

from fastapi import FastAPI
from starlette.responses import FileResponse

device = torch.device('cpu')

model, example_text = torch.hub.load(
    repo_or_dir='snakers4/silero-models',
    model='silero_tts',
    language='ru',
    speaker="v5_ru",
    trust_repo=True
)
model.to(device)
speakers = model.speakers
chosen_speaker = 'baya' if 'baya' in speakers else speakers[0]

app = FastAPI()
@app.post("/generate-tts")
async def generate_tts(text: str):
    try:
        audio = model.apply_tts(text=text, speaker=chosen_speaker, sample_rate=48000)
        sf.write('tts_silero.wav', audio, 48000)
        return {"filename": "tts_silero.wav",
                "status": "success"}

    except:
        ...
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.services.asr.registry import get_asr_provider

app = FastAPI(title="DJIBOUTI IS FAHAN API", description="API expérimentale pour les outils vocaux des langues de Djibouti.", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])
SUPPORTED_LANGUAGES = {"fr", "so", "ar", "aa"}
ALLOWED_CONTENT_TYPES = {"audio/wav", "audio/x-wav", "audio/mpeg", "audio/mp3", "audio/ogg", "audio/webm", "audio/mp4", "audio/m4a"}
MAX_AUDIO_BYTES = 20 * 1024 * 1024

class HealthResponse(BaseModel):
    status: str
    project: str
    version: str

@app.get("/api/health", response_model=HealthResponse)
async def health():
    return HealthResponse(status="ok", project="DJIBOUTI IS FAHAN", version="0.1.0")

@app.get("/api/v1/languages")
async def languages():
    return {"languages": [{"code":"fr","name":"Français","script":"Latn"},{"code":"so","name":"Soomaali","script":"Latn"},{"code":"ar","name":"العربية","script":"Arab","rtl":True},{"code":"aa","name":"Qafar","script":"Latn"}]}

@app.post("/api/v1/transcriptions")
async def create_transcription(language: str, audio: UploadFile = File(...)):
    if language not in SUPPORTED_LANGUAGES:
        raise HTTPException(status_code=400, detail="Langue non prise en charge.")
    if audio.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(status_code=415, detail="Format audio non accepté.")
    content = await audio.read(MAX_AUDIO_BYTES + 1)
    if not content:
        raise HTTPException(status_code=400, detail="Le fichier audio est vide.")
    if len(content) > MAX_AUDIO_BYTES:
        raise HTTPException(status_code=413, detail="Fichier trop volumineux (maximum 20 Mo).")
    provider = get_asr_provider()
    if not provider.is_configured:
        raise HTTPException(status_code=503, detail="Aucun moteur ASR n'est encore configuré. Le prototype vérifie le fichier, mais ne génère pas de transcription fictive.")
    raise HTTPException(status_code=501, detail="Le connecteur ASR sélectionné n'est pas encore implémenté.")

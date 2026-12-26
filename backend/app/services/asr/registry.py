import os

from app.services.asr.base import ASRProvider

class UnconfiguredASRProvider(ASRProvider):
    name = "unconfigured"

    @property
    def is_configured(self) -> bool:
        return False

    async def transcribe(self, audio: bytes, language: str, content_type: str = "audio/wav"):
        raise RuntimeError("Aucun moteur ASR n'est configuré.")

def get_asr_provider() -> ASRProvider:
    selected = os.getenv("ASR_PROVIDER", "unconfigured").strip().lower()
    if selected == "faster-whisper":
        from app.services.asr.faster_whisper_provider import FasterWhisperProvider
        return FasterWhisperProvider()
    return UnconfiguredASRProvider()

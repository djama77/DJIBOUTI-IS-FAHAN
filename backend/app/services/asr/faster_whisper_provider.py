import os
import tempfile
from functools import lru_cache
from pathlib import Path

from starlette.concurrency import run_in_threadpool

from app.services.asr.base import ASRProvider, TranscriptionResult

LANGUAGE_CODES = {"fr": "fr", "so": "so", "ar": "ar"}
AUDIO_SUFFIXES = {
    "audio/wav": ".wav", "audio/x-wav": ".wav",
    "audio/mpeg": ".mp3", "audio/mp3": ".mp3",
    "audio/ogg": ".ogg", "audio/webm": ".webm",
    "audio/mp4": ".mp4", "audio/m4a": ".m4a",
}


@lru_cache(maxsize=1)
def _load_model(model_size: str, device: str, compute_type: str):
    from faster_whisper import WhisperModel
    return WhisperModel(model_size, device=device, compute_type=compute_type)


class FasterWhisperProvider(ASRProvider):
    name = "faster-whisper"

    def __init__(self):
        self.model_size = os.getenv("WHISPER_MODEL", "small")
        self.device = os.getenv("WHISPER_DEVICE", "cpu")
        default_compute = "int8" if self.device == "cpu" else "float16"
        self.compute_type = os.getenv("WHISPER_COMPUTE_TYPE", default_compute)

    @property
    def is_configured(self) -> bool:
        try:
            from faster_whisper import WhisperModel  # noqa: F401
            return True
        except ImportError:
            return False

    async def transcribe(self, audio: bytes, language: str, content_type: str = "audio/wav") -> TranscriptionResult:
        if language not in LANGUAGE_CODES:
            raise ValueError(f"Le moteur faster-whisper n'est pas activé pour la langue {language}.")
        suffix = AUDIO_SUFFIXES.get(content_type)
        if suffix is None:
            raise ValueError("Format audio non pris en charge par le moteur.")
        return await run_in_threadpool(self._transcribe_sync, audio, language, suffix)

    def _transcribe_sync(self, audio: bytes, language: str, suffix: str) -> TranscriptionResult:
        model = _load_model(self.model_size, self.device, self.compute_type)
        temp_path = None
        try:
            with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp_audio:
                temp_audio.write(audio)
                temp_path = Path(temp_audio.name)
            segments, info = model.transcribe(
                str(temp_path),
                language=LANGUAGE_CODES[language],
                beam_size=5,
                vad_filter=True,
            )
            completed_segments = list(segments)
            transcript = " ".join(segment.text.strip() for segment in completed_segments).strip()
            return TranscriptionResult(
                text=transcript,
                language=info.language,
                provider=self.name,
                language_probability=float(info.language_probability),
            )
        finally:
            if temp_path is not None:
                temp_path.unlink(missing_ok=True)

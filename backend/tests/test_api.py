from fastapi.testclient import TestClient

import app.main as main
from app.services.asr.base import ASRProvider, TranscriptionResult

client = TestClient(main.app)

class FakeASRProvider(ASRProvider):
    name = "test-provider"

    @property
    def is_configured(self):
        return True

    async def transcribe(self, audio: bytes, language: str, content_type: str = "audio/wav"):
        return TranscriptionResult(text="Bonjour Djibouti", language=language, provider=self.name, language_probability=0.99)

class FakeWhisperProvider(FakeASRProvider):
    name = "faster-whisper"


class DisabledASRProvider(ASRProvider):
    name = "disabled"

    @property
    def is_configured(self):
        return False

    async def transcribe(self, audio: bytes, language: str, content_type: str = "audio/wav"):
        raise AssertionError("A disabled provider must not be called.")

def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_languages_endpoint_lists_four_languages():
    response = client.get("/api/v1/languages")
    assert response.status_code == 200
    assert {item["code"] for item in response.json()["languages"]} == {"fr", "so", "ar", "aa"}

def test_rejects_unknown_language():
    response = client.post("/api/v1/transcriptions?language=xx", files={"audio": ("sample.wav", b"RIFF", "audio/wav")})
    assert response.status_code == 400

def test_rejects_unsupported_content_type():
    response = client.post("/api/v1/transcriptions?language=fr", files={"audio": ("sample.txt", b"hello", "text/plain")})
    assert response.status_code == 415

def test_rejects_empty_audio():
    response = client.post("/api/v1/transcriptions?language=fr", files={"audio": ("empty.wav", b"", "audio/wav")})
    assert response.status_code == 400

def test_returns_service_unavailable_without_asr(monkeypatch):
    monkeypatch.setattr(main, "get_asr_provider", lambda: DisabledASRProvider())
    response = client.post("/api/v1/transcriptions?language=fr", files={"audio": ("sample.wav", b"RIFFdata", "audio/wav")})
    assert response.status_code == 503

def test_afar_requires_a_dedicated_engine(monkeypatch):
    monkeypatch.setattr(main, "get_asr_provider", lambda: FakeWhisperProvider())
    response = client.post("/api/v1/transcriptions?language=aa", files={"audio": ("sample.wav", b"RIFFdata", "audio/wav")})
    assert response.status_code == 422

def test_transcription_response_with_test_provider(monkeypatch):
    monkeypatch.setattr(main, "get_asr_provider", lambda: FakeASRProvider())
    response = client.post("/api/v1/transcriptions?language=fr", files={"audio": ("sample.wav", b"RIFFdata", "audio/wav")})
    assert response.status_code == 200
    payload = response.json()
    assert payload["text"] == "Bonjour Djibouti"
    assert payload["requested_language"] == "fr"
    assert payload["provider"] == "test-provider"
    assert payload["status"] == "completed"

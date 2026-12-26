from app.services.asr.base import ASRProvider

class UnconfiguredASRProvider(ASRProvider):
    name = "unconfigured"
    is_configured = False

    async def transcribe(self, audio: bytes, language: str):
        raise RuntimeError("Aucun moteur ASR n'est configuré.")

def get_asr_provider() -> ASRProvider:
    # Enregistrer ici un adaptateur après audit de licence et évaluation linguistique.
    return UnconfiguredASRProvider()

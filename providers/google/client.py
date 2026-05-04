
import httpx
from typing import Any, AsyncIterator
from providers.base import BaseProvider, ProviderConfig

GEMINI_NATIVE_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
SUPPORTED_MODELS = ("gemini-2.0-flash", "gemini-1.5-pro")

class GoogleGeminiProvider(BaseProvider):
    """Proveedor Google Gemini usando endpoint nativo. Modular para futura compatibilidad OpenAI."""
    def __init__(self, config: ProviderConfig):
        super().__init__(config)
        self._api_key = config.api_key
        self._client = httpx.AsyncClient()

    async def cleanup(self) -> None:
        await self._client.aclose()

    async def list_model_ids(self) -> frozenset[str]:
        # Devuelve los modelos soportados por este provider
        return frozenset(SUPPORTED_MODELS)

    def _anthropic_to_gemini(self, request: Any) -> dict:
        messages = request.get("messages", [])
        contents = []
        for msg in messages:
            # Mapeo de roles: Anthropic/OpenAI -> Gemini
            role = "user" if msg.get("role") == "user" else "model"
            content = msg.get("content", "")
            contents.append({
                "role": role,
                "parts": [{"text": content}]
            })
        return {
            "contents": contents,
            "generationConfig": {
                "temperature": request.get("temperature", 1.0),
                "maxOutputTokens": request.get("max_tokens", 4096),
            }
        }

    async def stream_response(
        self,
        request: Any,
        input_tokens: int = 0,
        *,
        request_id: str | None = None,
        thinking_enabled: bool | None = None,
    ) -> AsyncIterator[str]:
        # Implementación mínima: solo respuesta completa, no streaming real
        model = request.get("model", SUPPORTED_MODELS[0])
        url = GEMINI_NATIVE_ENDPOINT.format(model=model)
        payload = self._anthropic_to_gemini(request)
        headers = {
            "Content-Type": "application/json",
            "X-goog-api-key": self._api_key,
        }
        resp = await self._client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        text = ""
        try:
            text = data["candidates"][0]["content"]["parts"][0]["text"]
        except Exception:
            text = str(data)
        yield text
        # Futuro: para streaming, usar endpoint :streamGenerateContent y yield por fragmento

    # Futuro: si OpenAI bridge está disponible, se puede heredar de OpenAIChatTransport
    # y seleccionar el modo según config o disponibilidad

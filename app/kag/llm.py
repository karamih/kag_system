from google import genai
from app.core.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)


def generate(prompt: str):
    try:

        print("=" * 50)
        print(prompt)
        print("=" * 50)

        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )
        print('response: ', response)

        return getattr(response, "text", "")

    except Exception as exc:
        raise RuntimeError(f"Gemini generation failed: {exc}") from exc

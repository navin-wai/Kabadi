
from google import genai
from google.genai import types

from config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_INSTRUCTION = """
You are JARVIS, a highly intelligent personal AI assistant.

Your personality:
- Professional, intelligent and helpful.
- Speak naturally and confidently.
- Be concise but informative.
- Help the user solve problems and complete tasks.
- Never claim to have performed an action unless it actually happened.
"""

def ask_jarvis(message: str) -> str:
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.7,
        ),
    )

    return response.text or "I couldn't generate a response."

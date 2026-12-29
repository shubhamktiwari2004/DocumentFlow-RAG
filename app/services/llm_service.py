import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
import time

# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

# Validate API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables")

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_answer(question: str, context: list[str]) -> str:
    context_text = "\n\n".join(context)

    prompt = f"""
    You are a document-based question answering assistant.

    Answer the user's question using ONLY the provided document context.

    Instructions:
    1. Do not use external knowledge.
    2. Do not invent or assume information.
    3. If the answer is not available in the context, clearly say so.
    4. Give a clear and relevant answer.

    DOCUMENT CONTEXT:
    {context_text}

    USER QUESTION:
    {question}
    """

    start_time = time.perf_counter()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_level="LOW"
            ),
            max_output_tokens=1024
        )
    )

    elapsed = time.perf_counter() - start_time

    print(f"Gemini API time: {elapsed:.2f} seconds")

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text.strip()

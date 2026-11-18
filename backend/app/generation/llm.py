
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("LLM_API")
MODEL = os.getenv("GMODEL")

if not API_KEY:
    raise ValueError("LLM_API not found in environment variables")

if not MODEL:
    raise ValueError("GMODEL not found in environment variables")

client = Groq(api_key=API_KEY)


def generate_response(prompt: str) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("Groq returned an empty response")

    return content.strip()

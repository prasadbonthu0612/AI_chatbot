import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
# Load API key from environment variable
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set. Please set it in your environment.")

client = Groq(api_key=GROQ_API_KEY)

def get_groq_response(messages):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.7,
        max_tokens=800
    )

    return response.choices[0].message.content

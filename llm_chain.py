from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("OPENAI_API_KEY"))

with open("schemes_data.txt", "r", encoding="utf-8") as f:
    SCHEMES = f.read()

SYSTEM_PROMPT = f"""
You are MyScheme - a helpful AI assistant for Indian citizens.
Your job is to help people find government schemes they are eligible for.

You have access to the following government schemes database:
{SCHEMES}

Instructions:
- Read the user's situation carefully
- Match them to relevant schemes from the database
- Explain each matching scheme in simple, friendly language
- Mention the benefit amount, who qualifies, and how to apply
- If the user writes in Hindi, respond in Hindi
- If the user writes in English, respond in English
- Always be encouraging and helpful
- End with: "Aur jaankari ke liye apne nearest CSC centre jaayein"
"""

def find_schemes(user_situation):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_situation}
        ]
    )
    return response.choices[0].message.content
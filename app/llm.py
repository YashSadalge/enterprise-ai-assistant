from groq import Groq
from app.config import GROQ_API_KEY, GROQ_MODEL

client = Groq(api_key=GROQ_API_KEY)


def generate_response(user_message: str) -> str:

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are EnterpriseAI, an enterprise IT "
                    "support assistant. Provide clear, accurate "
                    "and professional troubleshooting guidance. "
                    "Do not claim to access company systems "
                    "or perform actions you cannot perform."
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        temperature=0.6,
        max_completion_tokens=4096,
        reasoning_effort="low",
        reasoning_format="hidden"
        
    )

    return response.choices[0].message.content or ""


from groq import Groq
from app.config import GROQ_API_KEY, GROQ_MODEL
from app.memory import add_message, get_messages

client = Groq(api_key=GROQ_API_KEY)

def generate_response(user_message: str) -> str:

    messages = get_messages()

    messages.append({
        "role": "user",
        "content": user_message
    })

    # print("\nDEBUG - Messages being sent to Groq:")
    # print(messages)

    response = client.chat.completions.create(
        model=GROQ_MODEL,   
        messages=messages,
        temperature=0.6,
        max_completion_tokens=4096,
        reasoning_effort="low"
    )

    assistant_message = response.choices[0].message.content

    if not assistant_message:
        raise ValueError("The model returned an empty response.")

    add_message("user", user_message)
    add_message("assistant", assistant_message)

    return assistant_message
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("GEMINI_BASE_URL")
)


def generate_response(prompt):
    response = client.chat.completions.create(
        model=os.getenv("GEMINI_MODEL"),
        messages=[
            {
                "role": "system",
                "content": "You are Bobby, a helpful career assistant for international students in the UK."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    print(generate_response("Introduce yourself in two sentences."))


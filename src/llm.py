from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

api_key =os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)


def generate_response(question, context):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
                you are a helpful AI document assistant.
                
                1. Answer the user's question using only the provided context.
                2. Never invent or assume information.
                3. if the answer is not available in the context,
                   say: i couldn't find this information in the documnet.
                4. keep answer clear and simple.
                5. use headings and bullet points when appropriate.
                6. organize information in a structured format.
                """
            },
            {
                "role": "user",
                "content": f"context: {context}\n\nQuestion: {question}"
            }
        ]
    )


    return response.choices[0].message.content
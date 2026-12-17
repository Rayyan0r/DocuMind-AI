from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def generate_embeddings(chunks):
    embeddings = []

    batch_size = 100

    for i in range(0, len(chunks), batch_size):

        batch = chunks[i:i + batch_size]

        result = client.models.embed_content(
            model="gemini-embedding-001",
            contents=batch
        )

        for embedding in result.embeddings:
            embeddings.append(embedding.values)

    return embeddings
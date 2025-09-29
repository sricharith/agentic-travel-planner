import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()
client = InferenceClient(token=os.getenv("HUGGINGFACE_API_KEY"))

def query_llm(prompt):
    return client.text_generation(prompt, max_new_tokens=200)
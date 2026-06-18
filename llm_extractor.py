import requests
import json
from Extraction_prompt import EXTRACTION_PROMPT

def extract_observations(text):

    prompt = f"""
    {EXTRACTION_PROMPT}

    DOCUMENT:

    {text}
    """

    response = requests.post(
        "http://localhost:8000/v1/chat/completions",
        json={
            "model":"Qwen/Qwen2.5-3B-Instruct",
            "messages":[
                {
                    "role":"user",
                    "content":prompt
                }
            ],
            "temperature":0
        }
    )

    result = response.json()

    content = (
        result["choices"][0]
        ["message"]["content"]
    )

    return json.loads(content)
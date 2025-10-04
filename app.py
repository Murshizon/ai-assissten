import json
from fastapi import FastAPI
from pydantic import BaseModel
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")  # pakai secret

app = FastAPI()

# load karakter dari JSON
with open("character.json", "r", encoding="utf-8") as f:
    character = json.load(f)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):
    messages = [
        {"role": "system", "content": character["system_prompt"]},
        {"role": "user", "content": req.message}
    ]
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages
    )
    return {
        "character": character["name"],
        "reply": response.choices[0].message["content"]
    }

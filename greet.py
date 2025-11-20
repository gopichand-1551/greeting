from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get("/")
async def greet(name: Optional[str] = None):
    if name and name.strip():
        welcome_message = f"{name.strip()}, Welcome to the Calculator App! 🧮"
    else:
        welcome_message = "Welcome to the Calculator App! 🧮"

    return {"message": welcome_message}

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Optional

# Create a FastAPI application instance
app = FastAPI()

# Set up Jinja2 templates to look in the current directory ('.')
templates = Jinja2Templates(directory=".")

# Define the route for the frontend
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Define the API endpoint for the greeting
@app.get("/api/greet")
async def greet(name: Optional[str] = None):
    """
    Returns a personalized welcome message for the calculator app.
    """
    if name and name.strip():
        welcome_message = f"{name.strip()}, Welcome to the Calculator App! 🧮"
    else:
        welcome_message = "Welcome to the Calculator App! 🧮"

    # Return the response as a JSON object
    # FastAPI automatically converts dicts to JSON
    return {"message": welcome_message}
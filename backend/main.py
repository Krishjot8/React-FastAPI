import uvicorn
import webbrowser
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# ----------------------
# CORS Configuration
# ----------------------

origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------
# Models
# ----------------------

class Fruit(BaseModel):
    name: str

class Fruits(BaseModel):
    fruits: List[Fruit]

# ----------------------
# In-memory database
# ----------------------

memory_db = {"fruits": []}

# ----------------------
# Routes
# ----------------------

@app.get("/fruits", response_model=Fruits)
def get_fruits():
    return Fruits(fruits=memory_db["fruits"])

@app.post("/fruits", response_model=Fruit)
def add_fruit(fruit: Fruit):
    memory_db["fruits"].append(fruit)
    return fruit

# ----------------------
# Run App
# ----------------------

if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:8000/docs")
    uvicorn.run(app, host="127.0.0.1", port=8000)
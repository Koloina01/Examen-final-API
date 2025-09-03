from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/ping")
def ping():
    return {"message": "pong"}

@app.post("/cars")

class Cars(BaseModel):
    name: str
    brand: str
    model: str


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Cloud Kitchen API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
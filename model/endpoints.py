from fastapi import FastAPI, Response
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import torch
import numpy as np
from PIL import Image
import io
import model_script as dm
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "This is a root of model microservice"}

@app.post("/get_header/")
async def create_item(item: Item):
    print(f"Received text: {item.text}")
    return dm.get_header(item.text)
from fastapi import FastAPI, UploadFile, File
from ocr_model import extract_text
from chatbot_model import get_chatbot_response
from nlp_model import process_text
from email_fetcher import fetch_emails
import shutil

app = FastAPI()

@app.get("/")
def home():
    return {"msg": "Metro Doc Buddy API is running 🚀"}

@app.post("/chat")
def chat(message: str):
    return {"response": get_chatbot_response(message)}

@app.post("/ocr")
async def ocr(file: UploadFile = File(...)):
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    text = extract_text(file_path)
    return {"extracted_text": text}

@app.post("/nlp")
def nlp(text: str):
    return process_text(text)

@app.get("/emails")
def emails():
    return {"emails": fetch_emails()}

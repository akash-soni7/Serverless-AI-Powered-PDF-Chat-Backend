from fastapi import FastAPI, UploadFile, File
from groq import Groq
from pydantic import BaseModel, Field
from mangum import Mangum
import PyPDF2
import io
import logging

# ==============================
# FastAPI App
# ==============================

app = FastAPI()

# ==============================
# Request Models
# ==============================

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=3)


class PDFQuestionRequest(BaseModel):
    question: str

# ==============================
# Logging
# ==============================

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# ==============================
# Groq Client
# ==============================

import os

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ==============================
# Temporary PDF Storage
# ==============================

pdf_text_storage = ""

# ==============================
# Health API
# ==============================

@app.get("/health")
def health():

    logger.info("Health API Called")

    return {
        "status": "API Working"
    }

# ==============================
# AI Chat API
# ==============================

@app.post("/chat")
async def chat(data: ChatRequest):
    logger.info(f"Incoming Payload: {data.dict()}")

    logger.info(f"Chat Payload: {data}")

    user_message = data.message

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    response = completion.choices[0].message.content

    return {
        "reply": response
    }

# ==============================
# Upload PDF API
# ==============================

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    global pdf_text_storage

    logger.info(f"Uploaded PDF: {file.filename}")

    contents = await file.read()

    pdf_reader = PyPDF2.PdfReader(io.BytesIO(contents))

    text = ""

    for page in pdf_reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    pdf_text_storage = text

    return {
        "message": "PDF uploaded successfully",
        "characters": len(text)
    }

# ==============================
# Ask Questions From PDF
# ==============================

@app.post("/ask-pdf")
async def ask_pdf(data: PDFQuestionRequest):
    question = data.question

    prompt = f"""
    Use the PDF content below to answer.

    PDF Content:
    {pdf_text_storage}

    Question:
    {question}
    """

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = completion.choices[0].message.content

    return {
        "answer": answer
    }

# ==============================
# Lambda Handler
# ==============================

handler = Mangum(app, api_gateway_base_path="/default")
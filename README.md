# 🚀 Serverless AI-Powered PDF Chat Backend

<div align="center">

# 🤖📄 AI Chat with PDF using FastAPI + AWS Lambda + API Gateway + Groq

### A Complete End-to-End Serverless AI Backend Project

<img src="https://img.shields.io/badge/FastAPI-Backend-green?style=for-the-badge" />
<img src="https://img.shields.io/badge/AWS-Lambda-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/API-Gateway-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Groq-AI-red?style=for-the-badge" />
<img src="https://img.shields.io/badge/CloudWatch-Monitoring-yellow?style=for-the-badge" />

</div>

---

# 📌 Project Overview

This project is a **Serverless AI-Powered Chat Backend** that:

✅ Accepts user chat messages
✅ Uploads and reads PDF files
✅ Answers questions from uploaded PDFs using AI
✅ Uses Groq LLM APIs for fast AI responses
✅ Runs completely serverless on AWS Lambda
✅ Uses API Gateway for public APIs
✅ Uses CloudWatch for monitoring and payload logging
✅ Can be tested using Postman or Swagger Docs

---

# 🎯 Main Goal of the Project

The goal of this project is to build a modern cloud-based AI backend where:

```text
User → API Gateway → AWS Lambda → FastAPI → Groq AI → Response
```

This architecture removes the need for:

❌ Traditional servers
❌ VPS hosting
❌ Manual backend infrastructure
❌ Long-running EC2 instances

Instead, AWS automatically scales the backend.

---

# 🧠 What Problem Does This Solve?

This project allows users to:

📄 Upload PDFs
💬 Ask questions from those PDFs
🤖 Get AI-generated responses instantly
☁️ Use fully serverless cloud infrastructure

---

# 🏗️ Final Architecture

```text
                ┌──────────────────┐
                │     USER         │
                └────────┬─────────┘
                         │
                         ▼
               ┌──────────────────┐
               │  API Gateway     │
               │  (Public APIs)   │
               └────────┬─────────┘
                        │
                        ▼
               ┌──────────────────┐
               │ AWS Lambda       │
               │ Serverless       │
               └────────┬─────────┘
                        │
                        ▼
               ┌──────────────────┐
               │ FastAPI Backend  │
               └────────┬─────────┘
                        │
            ┌───────────┴───────────┐
            ▼                       ▼
 ┌──────────────────┐    ┌──────────────────┐
 │ Groq AI API      │    │ PDF Processing   │
 │ LLM Responses    │    │ PyPDF2           │
 └──────────────────┘    └──────────────────┘
                        │
                        ▼
               ┌──────────────────┐
               │ CloudWatch Logs  │
               │ Monitoring       │
               └──────────────────┘
```

---

# 🛠️ Technologies Used

| Technology   | Purpose                     |
| ------------ | --------------------------- |
| FastAPI      | Backend API Framework       |
| AWS Lambda   | Serverless Compute          |
| API Gateway  | Public API Access           |
| Groq API     | AI Model Responses          |
| PyPDF2       | PDF Text Extraction         |
| Mangum       | Connect FastAPI with Lambda |
| CloudWatch   | Logging & Monitoring        |
| Postman      | API Testing                 |
| Swagger Docs | API Documentation           |
| Python       | Programming Language        |

---

# 📂 Final Project Structure

```text
ai-chat-pdf-backend/
│
├── main.py
├── requirements.txt
├── package/
│   ├── deployment.zip
│   ├── main.py
│   ├── fastapi/
│   ├── groq/
│   ├── mangum/
│   ├── pydantic/
│   └── ...dependencies
│
├── venv/
└── README.md
```

---

# ⚙️ Step-by-Step Complete Setup

# 🔹 STEP 1 — Create Project Folder

Created a folder:

```text
ai-chat-pdf-backend
```

This stores the complete backend project.

---

# 🔹 STEP 2 — Create Virtual Environment

Command:

```bash
python -m venv venv
```

## ✅ Why?

Virtual environment isolates dependencies.

Without this:

❌ Package conflicts can happen
❌ Global Python packages may break projects

---

# 🔹 STEP 3 — Activate Virtual Environment

## Windows:

```bash
venv\Scripts\activate
```

After activation:

```text
(venv)
```

appears in terminal.

---

# 🔹 STEP 4 — Install Dependencies

Command:

```bash
pip install fastapi==0.103.2 pydantic==1.10.13 uvicorn groq PyPDF2 python-multipart mangum boto3
```

---

# 📦 Dependency Explanation

| Package          | Purpose            |
| ---------------- | ------------------ |
| fastapi          | API framework      |
| pydantic         | Request validation |
| uvicorn          | Local server       |
| groq             | AI API client      |
| PyPDF2           | Read PDF files     |
| python-multipart | File uploads       |
| mangum           | Lambda adapter     |
| boto3            | AWS SDK            |

---

# 🔹 STEP 5 — Create `main.py`

This is the main backend file.

---

# 🧠 COMPLETE BACKEND CODE

```python
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel, Field
from groq import Groq
from mangum import Mangum
import PyPDF2
import io
import logging
import os

# ==============================
# FastAPI App
# ==============================

app = FastAPI()

# ==============================
# Logging
# ==============================

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# ==============================
# Groq Client
# ==============================

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ==============================
# Request Models
# ==============================

class ChatRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=3,
        max_length=500,
        description="User query message"
    )


class PDFQuestionRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        max_length=500,
        description="Question related to uploaded PDF"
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
# Chat API
# ==============================

@app.post("/chat")
async def chat(data: ChatRequest):

    logger.info(f"Incoming Chat Payload: {data.dict()}")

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

    logger.info(f"Uploaded PDF Name: {file.filename}")

    contents = await file.read()

    pdf_reader = PyPDF2.PdfReader(io.BytesIO(contents))

    text = ""

    for page in pdf_reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    logger.info(f"PDF Character Count: {len(text)}")

    pdf_text_storage = text

    return {
        "message": "PDF uploaded successfully",
        "characters": len(text)
    }

# ==============================
# Ask PDF API
# ==============================

@app.post("/ask-pdf")
async def ask_pdf(data: PDFQuestionRequest):

    logger.info(f"Incoming PDF Payload: {data.dict()}")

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
```

---

# 🔥 What Each API Does

| API           | Purpose                         |
| ------------- | ------------------------------- |
| `/health`     | Checks API status               |
| `/chat`       | AI Chat API                     |
| `/upload-pdf` | Upload PDF                      |
| `/ask-pdf`    | Ask questions from uploaded PDF |

---

# 🧪 Local Testing

# Run Server

```bash
uvicorn main:app --reload
```

---

# Swagger Docs

Open:

```text
http://127.0.0.1:8000/docs
```

---

# ☁️ AWS Lambda Deployment

# 🔹 STEP 1 — Create requirements.txt

```bash
pip freeze > requirements.txt
```

---

# 🔹 STEP 2 — Create Package Folder

```bash
mkdir package
```

---

# 🔹 STEP 3 — Install Dependencies Into Package

```bash
pip install -r requirements.txt -t package
```

---

# 🔹 STEP 4 — Copy Backend File

```bash
copy main.py package\
```

---

# 🔹 STEP 5 — Create Deployment ZIP

```bash
cd package
powershell Compress-Archive * deployment.zip -Force
```

---

# 📦 Why We Created ZIP?

AWS Lambda needs:

✅ Backend code
✅ Dependencies
✅ Libraries

inside one deployment package.

---

# ☁️ AWS Lambda Setup

# Create Lambda Function

| Setting       | Value       |
| ------------- | ----------- |
| Runtime       | Python 3.11 |
| Architecture  | x86_64      |
| Function Name | ai-chat-pdf |

---

# Upload ZIP

Uploaded:

```text
deployment.zip
```

---

# Runtime Handler

```text
main.handler
```

---

# Why?

Because:

```text
main.py → handler
```

Lambda format:

```text
filename.function
```

---

# ⚡ AWS Lambda Settings

# Timeout

Changed from:

```text
3 seconds
```

To:

```text
30 seconds
```

## ✅ Why?

Groq AI responses need time.

Without this:

❌ Lambda timeout error occurs.

---

# Memory

Recommended:

```text
512 MB
```

## ✅ Why?

Better performance.

---

# 🔐 Environment Variables

Added:

| KEY          | VALUE        |
| ------------ | ------------ |
| GROQ_API_KEY | Groq API Key |

---

# Why?

Avoids hardcoding secrets in code.

More secure.

---

# 🌐 API Gateway Setup

# Initial Setup

Created:

```text
ANY /{proxy+}
```

## What It Means?

API Gateway forwards all requests to Lambda.

---

# Later Added Explicit Routes

| Method | Route       |
| ------ | ----------- |
| GET    | /health     |
| POST   | /chat       |
| POST   | /upload-pdf |
| POST   | /ask-pdf    |

---

# ✅ Benefits of Explicit Routes

✅ Better API structure
✅ Better monitoring
✅ Route-level control
✅ Cleaner architecture
✅ Professional API design

---

# 🔥 Difference Between Proxy Route & Explicit Routes

## Before

```text
ANY /{proxy+}
```

Meaning:

```text
Send everything to Lambda.
```

---

## After

```text
POST /chat
GET /health
```

Meaning:

```text
API Gateway now understands routes individually.
```

---

# 📡 Final API Endpoints

## Health API

```text
GET
https://your-api-url/default/health
```

---

## Chat API

```text
POST
https://your-api-url/default/chat
```

Payload:

```json
{
  "message": "Explain AI"
}
```

---

## Upload PDF API

```text
POST
https://your-api-url/default/upload-pdf
```

Use:

```text
form-data
```

Key:

```text
file
```

Type:

```text
File
```

---

## Ask PDF API

```text
POST
https://your-api-url/default/ask-pdf
```

Payload:

```json
{
  "question": "Summarize the PDF"
}
```

---

# 🧪 Postman Testing

Used Postman to:

✅ Test APIs
✅ Send JSON payloads
✅ Upload PDFs
✅ Verify responses

---

# 📊 CloudWatch Logging

# What Was Logged?

```text
Incoming Chat Payload
Uploaded PDF Name
PDF Character Count
Incoming PDF Payload
```

---

# Example Logs

```text
Incoming Chat Payload:
{'message': 'Explain AI'}

Uploaded PDF Name:
resume.pdf

PDF Character Count:
2500
```

---

# ✅ Why Logging Is Important?

CloudWatch helps in:

✅ Monitoring
✅ Debugging
✅ Payload review
✅ Error tracking
✅ Request analysis

---

# 🔒 Payload Validation

Used:

```python
Field(..., min_length=3)
```

---

# What This Does?

## Valid Payload

```json
{
  "message": "Explain AI"
}
```

✅ Accepted.

---

## Invalid Payload

```json
{
  "message": "hi"
}
```

❌ Rejected automatically.

---

# Why Validation Is Important?

✅ Prevents invalid requests
✅ Protects APIs
✅ Improves backend reliability
✅ Makes APIs professional

---

# 🧠 AI Model Used

Model:

```text
llama-3.3-70b-versatile
```

Provided by:

```text
Groq
```

---

# Why Groq?

✅ Fast inference
✅ Free developer access
✅ Powerful LLMs
✅ Easy API integration

---

# 📄 PDF Processing Flow

```text
Upload PDF
     ↓
Read PDF using PyPDF2
     ↓
Extract text
     ↓
Store temporarily
     ↓
Send text + question to Groq
     ↓
Generate AI Answer
```

---

# 🧠 Chat Flow

```text
User Message
     ↓
API Gateway
     ↓
Lambda
     ↓
FastAPI
     ↓
Groq AI
     ↓
AI Response
```

---

# 🧩 Why Mangum Was Used?

FastAPI normally runs on servers.

AWS Lambda needs a special adapter.

Mangum converts:

```text
Lambda Events ↔ FastAPI Requests
```

---

# 🔥 Problems Faced During Development

## ❌ Pydantic Core Error

### Problem

Windows-installed dependencies were incompatible with Linux Lambda.

### Solution

Downgraded:

```text
fastapi==0.103.2
pydantic==1.10.13
```

---

## ❌ Lambda Timeout

### Problem

Groq response took longer than 3 seconds.

### Solution

Increased timeout:

```text
30 seconds
```

---

## ❌ Internal Server Errors

### Problem

Wrong ZIP structure.

### Solution

Created proper package structure.

---

## ❌ Route Not Found

### Problem

API Gateway stage mismatch.

### Solution

Used:

```python
api_gateway_base_path="/default"
```

---

# 🏆 Final Achievements

✅ Built FastAPI backend
✅ Integrated Groq AI APIs
✅ Implemented PDF Chat
✅ Deployed on AWS Lambda
✅ Configured API Gateway
✅ Added CloudWatch logging
✅ Added payload validation
✅ Created structured API routes
✅ Tested using Postman
✅ Built complete serverless architecture

---

# 🚀 Future Improvements

Can add later:

✅ Vector Database
✅ LangChain
✅ S3 PDF Storage
✅ JWT Authentication
✅ React Frontend
✅ Streaming Responses
✅ DynamoDB Chat History
✅ RAG Architecture

---

# 📚 What Was Learned?

This project teaches:

✅ Serverless Computing
✅ Cloud Deployment
✅ API Design
✅ AI Integration
✅ FastAPI Development
✅ AWS Lambda
✅ API Gateway
✅ CloudWatch Monitoring
✅ Payload Validation
✅ PDF Processing

---

# 💼 Resume Description

> Built a serverless AI-powered PDF Chat backend using FastAPI, AWS Lambda, API Gateway, Groq LLM APIs, CloudWatch monitoring, and PDF processing with PyPDF2.

---

# 👨‍💻 Author

Developed with:

❤️ FastAPI
☁️ AWS
🤖 Groq AI
📄 PDF Processing
🚀 Serverless Architecture

---

# ⭐ Final Project Summary

This project demonstrates a complete modern AI cloud backend architecture using:

✅ FastAPI
✅ AWS Lambda
✅ API Gateway
✅ Groq AI
✅ CloudWatch
✅ PDF AI Chat

with proper:

✅ Payload validation
✅ Logging
✅ Monitoring
✅ Structured routes
✅ Serverless deployment

---

<div align="center">

# 🎉 PROJECT COMPLETED SUCCESSFULLY 🎉

## 🚀 Serverless AI PDF Chat Backend

</div>

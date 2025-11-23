from fastapi import FastAPI
import boto3

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze_log(payload: dict):
    # Placeholder – will integrate with Bedrock later
    return {"analysis": "AI analysis will go here"}

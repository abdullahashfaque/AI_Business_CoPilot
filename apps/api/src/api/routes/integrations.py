from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from typing import List
import httpx
from src.core.config import settings

router = APIRouter()

# In a real microservices setup, you'd use a service discovery or config
AI_ENGINE_URL = "http://localhost:8000" 

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload a file and process it via the AI Engine.
    """
    # 1. Forward the file to the AI Engine for processing
    async with httpx.AsyncClient() as client:
        # Read file content to forward
        content = await file.read()
        files = {'file': (file.filename, content, file.content_type)}
        
        try:
            response = await client.post(
                f"{AI_ENGINE_URL}/api/v1/analyze/process-document",
                files=files,
                timeout=30.0
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise HTTPException(status_code=500, detail=f"AI Engine Error: {str(e)}")

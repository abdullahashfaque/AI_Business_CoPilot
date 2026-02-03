from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import httpx

router = APIRouter()

AI_ENGINE_URL = "http://localhost:8000"

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Dict[str, str]]] = []

@router.post("/sessions/current/messages")
async def send_message(request: ChatRequest):
    """
    Send a message to the AI Chatbot.
    """
    async with httpx.AsyncClient() as client:
        try:
            # Forward to AI Engine
            response = await client.post(
                f"{AI_ENGINE_URL}/api/v1/chat/query",
                json=request.model_dump(),
                timeout=30.0
            )
            response.raise_for_status()
            
            ai_data = response.json()
            
            # Format response for frontend
            return {
                "userMessage": {"role": "user", "content": request.message},
                "aiResponse": {
                    "role": "assistant", 
                    "content": ai_data["response"],
                    "metadata": {"context": ai_data["context"]}
                }
            }
            
        except httpx.HTTPError as e:
            raise HTTPException(status_code=500, detail=f"AI Service Error: {str(e)}")

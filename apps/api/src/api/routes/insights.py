from fastapi import APIRouter, HTTPException
import httpx

router = APIRouter()

AI_ENGINE_URL = "http://localhost:8000"

@router.get("/dashboard")
async def get_dashboard_insights():
    """
    Get automated insights from AI Engine.
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{AI_ENGINE_URL}/api/v1/insights/dashboard",
                timeout=30.0
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise HTTPException(status_code=500, detail=f"AI Service Error: {str(e)}")

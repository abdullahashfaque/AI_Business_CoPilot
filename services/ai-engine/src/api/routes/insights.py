from fastapi import APIRouter, HTTPException
from src.services.insights_service import insights_service

router = APIRouter()

@router.get("/dashboard")
async def get_dashboard_insights():
    """
    Get automated insights and recommendations for the dashboard.
    """
    try:
        data = await insights_service.generate_automated_insights()
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

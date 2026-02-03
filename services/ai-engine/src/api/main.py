from fastapi import FastAPI
from src.api.routes import analyze, chat, insights

app = FastAPI(title="AI Engine Service", version="1.0.0")

app.include_router(analyze.router, prefix="/api/v1/analyze", tags=["analyze"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])
app.include_router(insights.router, prefix="/api/v1/insights", tags=["insights"])

@app.get("/")
async def root():
    return {"message": "AI Engine Service", "status": "running"}

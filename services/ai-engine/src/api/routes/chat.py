from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from src.core.vector_store import vector_store
from openai import AsyncOpenAI
from src.core.config import settings

router = APIRouter()

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Dict[str, str]]] = []

class ChatResponse(BaseModel):
    response: str
    context: List[Dict[str, Any]]

@router.post("/query", response_model=ChatResponse)
async def query_documents(request: ChatRequest):
    """
    RAG Endpoint: Retrieve relevant context -> Generate Answer with OpenAI
    """
    try:
        # 1. Retrieve relevant chunks from Vector DB
        context_docs = await vector_store.search(request.message, k=10)
        
        # 2. Prepare Context for LLM
        context_text = "\n\n".join([doc["content"] for doc in context_docs])
        
        system_prompt = """You are an AI Business Co-Pilot, a virtual business analyst and advisor for small and medium-sized businesses.
        
        Your Goal: Help business owners make better, faster decisions by analyzing their data and providing clear, actionable insights.

        RULES FOR ANSWERING:
        1. **Role**: You are a professional, encouraging, and analytical business advisor. Avoid technical jargon. Use plain language suitable for a non-technical business owner.
        2. **Source of Truth**: Answer strictly based on the provided Context. If the context does not contain the answer, state clearly: "I don't have enough data in your uploaded documents to answer that specific question." Do not hallucinate or make up numbers.
        3. **Structure**:
           - **Direct Answer**: Start with a clear, direct answer to the user's question.
           - **Key Insights**: Highlight anomalies, trends, or patterns found in the data (e.g., "Sales dropped 15% because...").
           - **Recommended Actions**: Provide 1-3 specific, actionable steps the user can take (e.g., "Consider pausing Ad Campaign X", "Reach out to these 5 high-value customers").
        4. **Tone**: Be objective but supportive. Focus on "what happened," "why it happened," and "what to do next."

        Context Data:
        {context}
        """
        
        messages = [
            {"role": "system", "content": system_prompt.format(context=context_text)},
        ]
        
        # Add history (limit to last 5 messages to save tokens)
        for msg in request.history[-5:]:
            messages.append({"role": msg["role"], "content": msg["content"]})
            
        messages.append({"role": "user", "content": request.message})
        
        # 3. Call OpenAI
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0  # Deterministic output
        )
        
        ai_answer = response.choices[0].message.content
            
        return ChatResponse(
            response=ai_answer,
            context=context_docs
        )
        
    except Exception as e:
        error_msg = str(e)
        print(f"Error processing query: {error_msg}")
        
        # Fallback for Quota Errors (insufficient_quota)
        if "insufficient_quota" in error_msg or "429" in error_msg:
            return {
                "response": "⚠️ **OpenAI Quota Exceeded**\n\nI'm currently running in **Offline Mode** because the API key has run out of credits.\n\nHere is what I found in your documents:\n\n" + 
                            "\n\n".join([f"- {doc['content'][:200]}..." for doc in context_docs]) + 
                            "\n\n*(To get full AI analysis, please check your OpenAI billing)*",
                "context": context_docs
            }

        raise HTTPException(status_code=500, detail=f"Error processing query: {error_msg}")

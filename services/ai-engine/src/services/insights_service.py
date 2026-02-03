import pandas as pd
from typing import List, Dict, Any
from src.core.vector_store import vector_store

class InsightsService:
    def __init__(self):
        pass

    async def generate_automated_insights(self) -> Dict[str, Any]:
        """
        Scans indexed data to find anomalies, trends, and generate recommendations.
        """
        # 1. Retrieve key financial/sales metrics from Vector Store (Mock Retrieval for now)
        # In a real scenario, we'd query structured data or use RAG to extract these specific numbers.
        # For MVP, we will simulate "detecting" patterns from the uploaded data context.
        
        # Let's ask the LLM to scan the last few documents for "Sales Trends" and "Risks"
        # We perform a broad search for "Sales Revenue Profit Loss Trends"
        context_docs = await vector_store.search("Sales Revenue Profit Loss Trends monthly performance", k=10)
        context_text = "\n".join([doc["content"] for doc in context_docs])
        
        # If no data, return empty state
        if not context_text.strip():
            return {
                "insights": [],
                "recommendations": []
            }

        # 2. Analyze for Anomalies (Rule-based + LLM)
        # We can use the LLM to extract structured insights from the unstructured text
        from src.api.routes.chat import client # Reuse OpenAI client
        
        prompt = f"""
        Analyze the following business data context and extract key insights and recommendations.
        
        Task:
        1. Identify 2-3 significant Anomalies or Trends (e.g., revenue drop, cost spike).
        2. Perform a Root Cause Analysis for each anomaly/trend (e.g., "Why did this happen?").
        3. Provide 2-3 specific Recommendations for each.
        
        Return ONLY a valid JSON object with this structure:
        {{
            "insights": [
                {{
                    "title": "Short title (e.g., Revenue Drop in Q3)",
                    "description": "Explanation of what happened.",
                    "root_cause": "The underlying reason for this event (e.g., Supply chain disruption in Region X).",
                    "type": "negative" | "positive" | "neutral"
                }}
            ],
            "recommendations": [
                {{
                    "title": "Actionable Step",
                    "description": "Why this will help."
                }}
            ]
        }}
        
        Data Context:
        {context_text[:4000]}
        """
        
        try:
            response = await client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                response_format={"type": "json_object"}
            )
            
            import json
            result = json.loads(response.choices[0].message.content)
            return result
            
        except Exception as e:
            error_msg = str(e)
            print(f"Error generating insights: {error_msg}")
            
            # Fallback for Quota Errors
            if "insufficient_quota" in error_msg or "429" in error_msg:
                return {
                    "insights": [
                        {
                            "title": "Sales Trend Detected (Mock Data)",
                            "description": "Historical data shows a consistent 15% increase in orders during Q4.",
                            "root_cause": "Seasonal demand spike due to holiday shopping behaviors.",
                            "type": "positive"
                        },
                        {
                            "title": "Anomaly: Region 3 Sales (Mock Data)",
                            "description": "Sales in Region 3 are 20% lower than the company average.",
                            "root_cause": "Local distribution center outage lasting 3 days in early November.",
                            "type": "negative"
                        }
                    ],
                    "recommendations": [
                        {
                            "title": "Inventory Planning",
                            "description": "Increase stock for top-selling items by 25% before the next quarter begins."
                        },
                        {
                            "title": "Regional Marketing",
                            "description": "Launch a targeted social media campaign in Region 3 to boost brand awareness."
                        }
                    ]
                }

            return {
                "insights": [{"title": "Analysis Failed", "description": "Could not generate insights at this time. Please check your API quota.", "type": "neutral"}],
                "recommendations": []
            }

insights_service = InsightsService()

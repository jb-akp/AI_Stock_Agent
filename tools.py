import logging
from livekit.agents import function_tool, RunContext
from tavily import TavilyClient
import os

from dotenv import load_dotenv

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@function_tool()
async def get_stock_analysis(stock_name: str) -> str:
    """Get stock analysis from Tavily API for any stock by name or ticker."""

    response = tavily_client.search(
        query=f"{stock_name} stock current price performance news analysis",
        search_depth="basic",
        topic="finance",
        max_results=2,
        include_answer=True,
        time_range="day"
    )
    
    return response["answer"]
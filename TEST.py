from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()
import os


# Step 1. Instantiating your TavilyClient
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Step 2. Executing the search request
response = tavily_client.search("How is Meta's stock doing?", include_answer=True)

# Step 3. Printing the search results
print(response["answer"])
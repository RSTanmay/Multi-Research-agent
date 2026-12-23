import os
from dotenv import load_dotenv
from tavily import TavilyClient 
from langchain_core.tools import tool

load_dotenv()
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))




@tool
def web_search(query: str) -> str:
     """
    Search the internet for information about a given topic.
    Use this tool whenever external or recent information is required.
    """
     response = tavily.search(
          query=query,
          search_depth = "basic",
          max_results=5
     
     )

     results=[]

     for item in response["results"]:

          results.append(
               f"""
Title: {item['title']}
URL: {item['url']}
Content: {item['content']}"""
               
          )

    
     return "\n\n".join(results)
import os
from typing import Dict, List
from tavily import TavilyClient

def search_jobs_tavily(query: str, location: str = "", max_results: int = 5) -> List[Dict]:
    """Search for job postings using Tavily API"""
    tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    
    # Build search query
    search_query = f"{query} jobs"
    if location:
        search_query += f" in {location}"
    
    # Add site filters for job boards
    search_query += " site:linkedin.com/jobs OR site:indeed.com OR site:glassdoor.com"
    
    # Perform search
    results = tavily_client.search(
        query=search_query,
        max_results=max_results,
        search_depth="basic"
    )
    
    # Extract relevant job information
    jobs = []
    for result in results.get('results', []):
        jobs.append({
            'title': result.get('title', 'N/A'),
            'url': result.get('url', 'N/A'),
            'content': result.get('content', 'N/A'),
            'score': result.get('score', 0)
        })
    
    return jobs


def format_job_results(jobs: List[Dict]) -> str:
    """Format job results into a readable string"""
    if not jobs:
        return "No jobs found."
    
    formatted = f"Found {len(jobs)} job postings:\n\n"
    
    for i, job in enumerate(jobs, 1):
        formatted += f"Job {i}:\n"
        formatted += f"Title: {job['title']}\n"
        formatted += f"URL: {job['url']}\n"
        formatted += f"Description: {job['content'][:300]}...\n"
        formatted += f"Relevance Score: {job['score']:.2f}\n"
        formatted += "-" * 80 + "\n\n"
    
    return formatted
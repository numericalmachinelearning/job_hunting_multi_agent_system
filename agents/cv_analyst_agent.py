import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from typing import List, Dict


class CVAnalyst:
    """Agent responsible for analyzing CV and matching with jobs"""
    
    def __init__(self, model_name: str = "gpt-4o-mini"):
        self.llm = ChatOpenAI(temperature=0, model_name=model_name)
    
    def analyze_match(self, cv_text: str, jobs: List[Dict]) -> dict:
        """Analyze CV against job postings and rank them"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert career advisor analyzing CV-job matches.
            Analyze the candidate's CV against each job posting and:
            1. Rank jobs from best to worst match (1 being best)
            2. For each job, provide:
               - Match score (0-100)
               - Key matching skills
               - Missing requirements
               - Brief recommendation
            
            Be specific and actionable."""),
            ("user", """Candidate CV:
{cv_text}

Job Postings:
{jobs_text}

Please analyze and rank these jobs for this candidate.""")
        ])
        
        # Format jobs into text
        jobs_text = ""
        for i, job in enumerate(jobs, 1):
            jobs_text += f"\nJob {i}:\n"
            jobs_text += f"Title: {job.get('title', 'N/A')}\n"
            jobs_text += f"URL: {job.get('url', 'N/A')}\n"
            jobs_text += f"Description: {job.get('content', 'N/A')}\n"
            jobs_text += "-" * 80 + "\n"
        
        # Create chain and invoke
        chain = prompt | self.llm
        
        result = chain.invoke({
            "cv_text": cv_text,
            "jobs_text": jobs_text
        })
        
        return {
            "analysis": result.content,
            "num_jobs_analyzed": len(jobs)
        }


if __name__ == "__main__":
    # Test the agent
    from dotenv import load_dotenv
    load_dotenv()
    
    analyst = CVAnalyst()
    
    sample_cv = "Experienced Python developer with 5 years in machine learning and data science."
    sample_jobs = [
        {"title": "ML Engineer", "url": "http://example.com", "content": "Looking for ML engineer with Python experience"}
    ]
    
    result = analyst.analyze_match(sample_cv, sample_jobs)
    print(result)
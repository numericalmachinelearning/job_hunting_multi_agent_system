import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from typing import Dict, Any
from agents.job_retriever_agent import JobRetriever
from agents.cv_analyst_agent import CVAnalyst


class Supervisor:
    """
    Supervisor agent that coordinates the workflow between workers
    Manages state and delegates tasks to JobRetriever and CVAnalyst
    """
    
    def __init__(self):
        self.job_retriever = JobRetriever()
        self.cv_analyst = CVAnalyst()
        self.state = {}  # In-memory state store
    
    def update_state(self, key: str, value: Any):
        """Update the in-memory state"""
        self.state[key] = value
        print(f"[Supervisor] State updated: {key}")
    
    def get_state(self, key: str) -> Any:
        """Retrieve value from state"""
        return self.state.get(key, None)
    
    def run_workflow(self, job_query: str, location: str, cv_text: str) -> Dict[str, Any]:
        """
        Main workflow orchestration:
        1. Retrieve job postings
        2. Analyze CV against jobs
        3. Return results
        """
        print("\n" + "="*80)
        print("STARTING JOB MATCHING WORKFLOW")
        print("="*80 + "\n")
        
        # Step 1: Store CV in state
        print("[Supervisor] Step 1: Storing CV in state...")
        self.update_state("cv_text", cv_text)
        
        # Step 2: Delegate job search to JobRetriever
        print(f"[Supervisor] Step 2: Delegating job search to JobRetriever...")
        print(f"[Supervisor] Query: {job_query}, Location: {location}\n")
        
        job_results = self.job_retriever.search(job_query, location)
        self.update_state("job_results", job_results)
        
        jobs = job_results.get("jobs", [])
        print(f"[Supervisor] Retrieved {len(jobs)} job postings\n")
        
        # Step 3: Delegate CV analysis to CVAnalyst
        print("[Supervisor] Step 3: Delegating CV analysis to CVAnalyst...\n")
        
        analysis_results = self.cv_analyst.analyze_match(cv_text, jobs)
        self.update_state("analysis", analysis_results)
        
        # Step 4: Compile final results
        print("\n[Supervisor] Step 4: Compiling final results...")
        
        final_results = {
            "query": job_query,
            "location": location,
            "jobs_found": len(jobs),
            "jobs": jobs,
            "analysis": analysis_results.get("analysis", ""),
            "workflow_status": "completed"
        }
        
        self.update_state("final_results", final_results)
        
        print("\n" + "="*80)
        print("WORKFLOW COMPLETED")
        print("="*80 + "\n")
        
        return final_results


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    # Test the supervisor
    supervisor = Supervisor()
    
    sample_cv = """John Doe
    Senior Machine Learning Engineer
    
    Experience:
    - 5 years in machine learning and AI
    - Expert in Python, TensorFlow, PyTorch
    - Built recommendation systems at scale
    - Strong background in NLP and computer vision
    """
    
    results = supervisor.run_workflow(
        job_query="machine learning engineer",
        location="San Francisco",
        cv_text=sample_cv
    )
    
    print("\nFinal Analysis:")
    print(results["analysis"])
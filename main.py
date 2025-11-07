import os
from dotenv import load_dotenv
from agents.supervisor_agent import Supervisor

load_dotenv()


def main():
    """
    Main entry point for the multi-agent job matching system
    """
    print("Initializing Multi-Agent Job Matching System...")
    
    # Initialize supervisor (which manages workers and state)
    supervisor = Supervisor()
    
    # Read CV from file
    try:
        with open('cv.txt', 'r', encoding='utf-8') as f:
            candidate_cv = f.read()
    except FileNotFoundError:
        print("Warning: cv.txt not found. Using sample CV.")
        candidate_cv = """Jane Smith
        Machine Learning Engineer
        
        Experience:
        - 4 years in machine learning and data science
        - Proficient in Python, scikit-learn, TensorFlow, PyTorch
        - Developed production ML models for recommendation systems
        - Experience with AWS and cloud deployment
        - Strong foundation in statistics and algorithms
        
        Education:
        - MS in Computer Science, Stanford University
        - BS in Mathematics, UC Berkeley
        """
    
    # Define search parameters
    job_query = "machine learning engineer"
    location = "San Francisco"
    
    print(f"\nSearching for: {job_query}")
    print(f"Location: {location}\n")
    
    # Run the workflow
    results = supervisor.run_workflow(
        job_query=job_query,
        location=location,
        cv_text=candidate_cv
    )
    
    # Display results
    print("\n" + "="*80)
    print("RESULTS SUMMARY")
    print("="*80)
    print(f"\nJobs Found: {results['jobs_found']}")
    print(f"\nStatus: {results['workflow_status']}")
    print("\n" + "-"*80)
    print("MATCH ANALYSIS")
    print("-"*80)
    print(results['analysis'])
    
    return results


if __name__ == "__main__":
    results = main()
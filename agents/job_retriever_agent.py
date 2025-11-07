import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
from tools.job_search_tool import search_jobs_tavily, format_job_results


class JobRetriever:
    """Agent responsible for searching and retrieving job postings"""
    
    def __init__(self, model_name: str = "gpt-4o-mini"):
        self.llm = ChatOpenAI(temperature=0, model_name=model_name)
        self.tools = self._setup_tools()
        self.agent_executor = self._setup_agent()
    
    def _setup_tools(self):
        """Setup tools for the agent"""
        return [
            Tool(
                name="Search Jobs",
                func=lambda query: format_job_results(
                    search_jobs_tavily(query, max_results=5)
                ),
                description="Search for job postings. Input should be job title and location, e.g., 'machine learning engineer in San Francisco'"
            )
        ]
    
    def _setup_agent(self):
        """Setup the ReAct agent"""
        # Pull the ReAct prompt from LangChain hub
        prompt = hub.pull("hwchase17/react")
        
        # Create the agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # Create executor
        return AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=3
        )
    
    def search(self, job_query: str, location: str = "") -> dict:
        """Search for jobs based on query and location"""
        # Build the input query
        search_input = f"{job_query}"
        if location:
            search_input += f" in {location}"
        
        # Execute agent
        result = self.agent_executor.invoke({
            "input": f"Search for {search_input} and return the job postings found."
        })
        
        # Extract job data from raw results
        raw_jobs = search_jobs_tavily(search_input, max_results=5)
        
        return {
            "query": search_input,
            "jobs": raw_jobs,
            "agent_output": result.get("output", "")
        }


if __name__ == "__main__":
    # Test the agent
    from dotenv import load_dotenv
    load_dotenv()
    
    retriever = JobRetriever()
    results = retriever.search("machine learning engineer", "San Francisco")
    print(results)
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from typing import List, Optional
from pydantic import BaseModel, Field



load_dotenv()

class Source(BaseModel):
    """ Source for a source used by agent """
    url : str = Field(description="The url of the source")

class JobPosting(BaseModel):
    """ Schema for agent response with answer and sources"""
    title: Optional[str] = Field(description="The title of the job posting")
    company: str = Field(description="The company of the job posting")
    location: str = Field(description="The location of the job posting")
    description: str = Field(description="The description of the job posting")
    answer: str = Field(description="Agent's answer to the question")
    sources: List[Source] = Field(default_factory=list, description="The sources of the job posting")

def main():

    agent = create_agent(
        tools=[TavilySearch()], model=ChatOpenAI(temperature=0, model="gpt-4o-mini"),
        response_format=JobPosting
    )

    response = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="search 3 job posting on linkedin for software engineer in bay area"
                )
            ]
        }
    )
    print(response)


if __name__ == "__main__":
    main()

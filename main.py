from dotenv import load_dotenv

load_dotenv()

from langchain_classic import hub
from langchain_classic.agents import AgentExecutor
from langchain_classic.agents.react.agent import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
# from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

from prompt import REACT_PROMPT_WITH_FORMAT_INSTRUCTIONS
from schema import AgentResponse

tools = [TavilySearch()]
# output_parser = PydanticOutputParser(pydantic_object=AgentResponse)
react_prompt_with_format_instructions = PromptTemplate(
    template=REACT_PROMPT_WITH_FORMAT_INSTRUCTIONS,
    input_variables=["input", "tools", "tool_names", "agent_scratchpad"],
).partial(
    format_instructions="",
)
"""
.partial(format_instructions=...) is used to permanently inject the output parser’s schema instructions into the prompt so the agent consistently produces structured, machine-parseable output without requiring runtime injection.
"""
llm = ChatOpenAI(temperature=0, model="gpt-4")
structured_llm = llm.with_structured_output(AgentResponse)

agent = create_react_agent(
    llm=llm, tools=tools, prompt=react_prompt_with_format_instructions
)


agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
extract_output = RunnableLambda(lambda x: x["output"])
# parse_output = RunnableLambda(lambda x: output_parser.parse(x))

chain = agent_executor | extract_output | structured_llm

response = chain.invoke(
    {
        "input": "search for a job posting for an ai engineer in lucknow on linkedin and list the details of the job posting"
    }
)
print(response)


def main():
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()

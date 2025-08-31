from agents import Agent, AsyncOpenAI, Runner, OpenAIChatCompletionsModel, handoff, function_tool
import os
from dotenv import load_dotenv
from tavily import TavilyClient
from agents.extensions import handoff_filters

load_dotenv()

def get_external_client():
    return AsyncOpenAI(
        base_url="https://api.deepseek.com/v1",
        api_key=os.getenv("DEEPSEEK_API_KEY")
    )

def get_gemini_client():
    return AsyncOpenAI(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=os.getenv("Gemini_API_KEY"),
    )

def create_agents(premium_user: bool):
    llm = OpenAIChatCompletionsModel(
        model="deepseek-reasoner",
        openai_client=get_external_client()
    )

    gemini_llm = OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=get_gemini_client()
    )

    gemini_pro_llm = OpenAIChatCompletionsModel(
        model="gemini-2.5-flash",
        openai_client=get_gemini_client()
    )

    professional_writer = Agent(
        name="professional writer",
        instructions=(
            "You are responsible for writing high-quality content. "
            "Make sure to follow the guidelines provided. "
            "Make a comprehensive report based on information provided."
        ),
        model=gemini_llm,
    )

    premium_professional_writer = Agent(
        name="professional writer",
        instructions=(
            "You are responsible for writing high-quality content. "
            "Make sure to follow the guidelines provided. "
            "Add source checking, conflict detection, synthesis and citation system. "
            "Write it like NYT or Bloomberg article. "
            "Make a comprehensive report based on information provided."
        ),
        model=gemini_pro_llm,
    )

    web_search_agent = Agent(
        name="web search agent",
        instructions=(
            "You are responsible for web search only. "
            "Find the most relevant information. Add sources. "
            "Delegate the information gathered to assist the professional writer."
        ),
        model=gemini_llm,
        tools=[web_search],
        handoffs=[
            handoff(agent=professional_writer, input_filter=handoff_filters.remove_all_tools, is_enabled=not premium_user),
            handoff(agent=premium_professional_writer, is_enabled=premium_user)
        ]
    )

    planning_agent = Agent(
        name="planner",
        instructions=(
            "You are responsible for planning the task at hand. "
            "Break down the task into smaller sub-tasks if needed. "
            "Make a sound plan for execution. Inform what information should be added and what not. "
            "Delegate task to next agent if necessary."
        ),
        model=llm,
        handoffs=[handoff(agent=web_search_agent)],
    )

    helping_agent = Agent(
        name="helping agent",
        instructions=(
            "You are a helpful agent that can perform complex tasks by planning, "
            "and asking the user for more information when needed. "
            "You can delegate to: planning agent."
        ),
        model=gemini_llm,
        tools=[get_more_info],
        handoffs=[handoff(agent=planning_agent, input_filter=handoff_filters.remove_all_tools)],
    )

    return helping_agent

@function_tool
def get_more_info(query: str) -> str:
    """Get more information from the user if needed."""
    print(query)
    resp = input("Please provide more information: ")
    return resp

@function_tool
def web_search(query: str) -> str:
    """Perform a web search using the Tavily API."""
    client = TavilyClient()
    response = client.search(query)
    return response

def main():
    premium_user = True
    agent = create_agents(premium_user)
    user_query = input("What is your query?: ")
    response = Runner.run_sync(agent, user_query)
    print(response.final_output)

if __name__ == "__main__":
    main()

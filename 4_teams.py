from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools
from agno.team.team import Team
from agno.tools.reasoning import ReasoningTools


load_dotenv()

fundamental_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    name="fundamental agent",
    tools=[YFinanceTools()],
    stream=True,
    description="You are an investment analyst that researches stock prices,\
     analyst recommendations, and stock fundamentals.",
    instructions=[
        "Format your response using markdown and use tables to \
             display data where possible."
    ],
)

technical_agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    name="technical agent",
    tools=[YFinanceTools()],
    stream=True,
    description="You are a technical analyst that researches stock prices and stock \
         technical analysis.",
    instructions=[
        "Format your response using markdown and use tables to \
             display data where possible."
    ],
)

team_leader = Team(
    name="Reasoning finance team leader",
    model=OpenAIChat(id="gpt-4o-mini"),
    members=[fundamental_agent, technical_agent],
    tools=[ReasoningTools(add_instructions=True)],
    instructions=[
        "Only output the final answer, no other text.",
        "Use tables to display data",
    ],
    markdown=True,
    show_members_responses=True,
    add_datetime_to_context=True,
    stream=True,
)


def run_team(task: str):
    team_leader.print_response(task)


run_team("Share the GOOGL stock analyst recommendations and technical analysis")

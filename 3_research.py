from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools


load_dotenv()

agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    tools=[YFinanceTools()],
    stream=True,
    description="You are an investment analyst that researches stock prices,\
     analyst recommendations, and stock fundamentals.",
    instructions=[
        "Format your response using markdown and use tables to \
             display data where possible."
    ],
)

agent.print_response(
    "Share the GOOGL stock price, analyst recommendations and fundamental analysis",
    markdown=True,
    stream=True,
    stream_intermediate_steps=True,
    show_full_reasoning=True,
)

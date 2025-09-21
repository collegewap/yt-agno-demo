from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.models.openai import OpenAIChat


load_dotenv()

agno_agent = Agent(
    # model=Groq(id="openai/gpt-oss-20b"),
    model=OpenAIChat(id="gpt-4o-mini"),
    tools=[DuckDuckGoTools()],
    instructions="You are a helpful cricket expert.\
         Answer questions regarding cricket only.",
    markdown=True,
    add_datetime_to_context=True,
)

agno_agent.print_response(
    "Who won the Asia cup match between India and Oman yesterday?"
)

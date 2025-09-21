from agno.agent import Agent
from agno.db.sqlite import SqliteDb

from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
from rich.pretty import pprint
from uuid import uuid4


load_dotenv()

db = SqliteDb(db_file="agno.db")

db.clear_memories()


agent = Agent(
    db=db,
    model=OpenAIChat(id="gpt-4o-mini"),
    add_history_to_context=True,
)

session_id = str(uuid4())


agent.print_response(
    "What is the capital of Norway?", stream=True, session_id=session_id
)

agent.print_response(
    "What is the best time to visit it?", stream=True, session_id=session_id
)

session = agent.get_session(session_id=session_id)
print("Session:")
pprint(session)

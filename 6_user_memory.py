from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
from rich.pretty import pprint
from uuid import uuid4

load_dotenv()

# Setup your database
db = SqliteDb(db_file="agno.db")


# Setup your Agent with the database
agent = Agent(
    db=db,
    model=OpenAIChat(id="gpt-4o-mini"),
    enable_user_memories=True,
)

session_id = str(uuid4())
john_doe_id = "john_doe@example.com"

agent.print_response(
    "My name is John and I work at Google.",
    stream=True,
    user_id=john_doe_id,
    session_id=session_id,
)

agent.print_response(
    "Where do I work?",
    stream=True,
    user_id=john_doe_id,
    session_id=session_id,
)

memories = agent.get_user_memories(
    user_id=john_doe_id,
)
print("John Doe's memories:")
pprint(memories)


agent.print_response(
    "Actually I switched to Meta.",
    stream=True,
    user_id=john_doe_id,
    session_id=session_id,
)

memories = agent.get_user_memories(
    user_id=john_doe_id,
)
print("John Doe's memories:")
pprint(memories)

agent.print_response(
    "Where do I work?",
    stream=True,
    user_id=john_doe_id,
    session_id=session_id,
)

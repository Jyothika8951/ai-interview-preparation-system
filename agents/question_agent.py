from dotenv import load_dotenv
load_dotenv()

from agno.agent import Agent
from agno.models.groq import Groq

question_agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    description="Interview Question Generator"
)
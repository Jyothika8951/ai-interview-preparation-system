from dotenv import load_dotenv
import os

load_dotenv()

from agno.agent import Agent
from agno.models.groq import Groq

feedback_agent = Agent(
    model=Groq(
        id="llama-3.3-70b-versatile"
    )
)
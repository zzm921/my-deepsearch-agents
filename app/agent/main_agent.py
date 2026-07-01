from pathlib import Path

from deepagents import create_deep_agent
from app.agent.llm import llm

file_path=Path(__file__).parent

main_agent= create_deep_agent(
    model=llm,
    system_prompt="""
    
    """,
    subagents=[]
)
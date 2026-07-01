from deepagents import create_deep_agent
from langgraph.store.memory import  InMemoryStore

from app.agent.llm import llm

store = InMemoryStore()
from deepagents.backends import StoreBackend

backend = StoreBackend()
main_agent=create_deep_agent(
    model=llm,
    backend=backend,
    store=store,
    system_prompt="""
    你是一个智能助手
    当用户提供重要个人信息时，请保存到 user_profile.txt
    当用户询问个人信息时，请从 user_profile.txt 中读取
    """
)

import os

from dotenv import load_dotenv, find_dotenv
from langchain.chat_models import init_chat_model

load_dotenv(find_dotenv())
llm =init_chat_model(
    model='deepseek-v3',
    model_provider='openai',
    api_key=os.getenv('DEEPSEEK_APIKEY'),
    base_url=os.getenv('DEEPSEEK_URL'),
)


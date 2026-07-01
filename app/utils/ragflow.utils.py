from ragflow_sdk import RAGFlow
import  os
from dotenv import load_dotenv
load_dotenv()




ragflow_client = RAGFlow(
    base_url=os.getenv("ragflow_url"),
    api_key=os.getenv("ragflow_apikey")
)



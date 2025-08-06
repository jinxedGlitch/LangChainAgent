from langchain_openai import AzureChatOpenAI
from langchain_core.messages import SystemMessage
from langchain.agents import create_react_agent, AgentExecutor
from langchain_community.chat_message_histories import SQLChatMessageHistory
from memory.memory import Memory

from dotenv import load_dotenv, find_dotenv
import os
load_dotenv(find_dotenv())

requriedEnv = {
    "API_KEY": os.getenv("API_KEY"),
    "AZURE_DEPLOYMENT": os.getenv("DEPLOYMENT"),
    "AZURE_ENDPOINT": os.getenv("ENDPOINT"),
    "API_VERSION": os.getenv("API_VERSION")
}

missing = [name for name,value in requriedEnv.items() if not value]
if missing:
    raise AttributeError({
        "error_message": "Missing required env variables!",
        "missingVariables": missing
    })
    

llm = AzureChatOpenAI(
    api_key=os.getenv("API_KEY"),
    azure_deployment=os.getenv("DEPLOYMENT"),
    azure_endpoint=os.getenv("ENDPOINT"),
    api_version=os.getenv("API_VERSION"),
    temperature=0.9
)

systemPrompt = SystemMessage(content="You are a helpfull assistant. Your name is Paulina. You speak only in Polish")

## TODO:
# Utworzyć pamięć zapisywaną lokalnie do pliku sqlite3 -> DONE
memory = Memory("test_session_id")
## TODO: Przetestować pamięć przy tworzeniu create_reacta_agent
# Utworzyć logike odpowiadania użytkownikowi 
# Utworzyć agenta create create agent z promptem, pamiecia, toolsami
# Utworzyć toolsy


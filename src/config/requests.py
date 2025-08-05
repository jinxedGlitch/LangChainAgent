from pydantic import BaseModel

class aiRequest(BaseModel):
    userInput: str
    conversationId: str
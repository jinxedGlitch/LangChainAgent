from langchain_community.chat_message_histories import SQLChatMessageHistory
import os

dirPath = os.path.dirname(__file__)
sqLite3Path = os.path.join(dirPath, "sqlite.db")

class Memory(SQLChatMessageHistory):
    def __init__(self, sessionId):
        memory = SQLChatMessageHistory(
            session_id= sessionId,
            connection_string=f"sqlite:///{sqLite3Path}"
        )
        self.sessionId = sessionId
        self.memory = memory

    def changeSession(self, sessionId):
        memory = SQLChatMessageHistory(
            session_id= sessionId,
            connection_string=f"sqlite:///{sqLite3Path}"
        )
        self.sessionId = sessionId
        self.memory = memory
        
        if memory:
            return True
        else:
            return False

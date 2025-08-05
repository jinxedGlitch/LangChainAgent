from fastapi import FastAPI, Response
from pydantic import BaseModel

from src.app import app
from src.config.requests import aiRequest

server = FastAPI()
## TODO: Response format wiadomości
## TODO: Autoryzacja za pomocą tokena JWT
## TODO: Zrozumieć jak działają __init__ i zarządzanie paczkami w pythonie.
@server.post("/ai")
def ai(req: aiRequest, res: Response):
    result = app.run(aiRequest)
    res.status_code = 200
    return {"result": result}


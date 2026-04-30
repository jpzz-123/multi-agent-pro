from fastapi import FastAPI
from pydantic import BaseModel
from backend.agent.core import run_agent

app = FastAPI()

class Req(BaseModel):
    query: str

@app.post("/run")
def run(req: Req):
    result = run_agent(req.query)
    return {"result": result}

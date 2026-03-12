from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_research

app = FastAPI()


class Query(BaseModel):
    topic: str


@app.post("/research")
def research(query: Query):

    result = run_research(query.topic)

    return {"report": result}
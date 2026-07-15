from fastapi import FastAPI
from pydantic import BaseModel
from agents.graph import run_research_agent

app = FastAPI(title="Autonomous Research Agent")

class ResearchRequest(BaseModel):
    topic: str

@app.get("/")
def home():
    return {"message": "Autonomous Research Agent is running"}


@app.post("/research")
def research(request: ResearchRequest):
    result = run_research_agent(request.topic)

    return {
        "topic": result["topic"],
        "plan": result["plan"],
        "findings": result["findings"],
        "reflection_notes": result["reflection_notes"],
        "final_report": result["final_report"],
        "output_path": result["output_path"]
    }


import os

from dotenv import load_dotenv
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from agent_controller import ResearchAgent
from app.routes import router

load_dotenv()

app = FastAPI(title="ResearchAgent API")

cors_origins = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/agent")
def run_research_agent(q: str = Query(..., description="Your research question")):
    agent = ResearchAgent(query=q)
    output = agent.run()

    return {
        "original_query": q,
        "plan": agent.plan,
        "thought_log": agent.thought_log,
        "results": {
            "papers": output.get("papers", []),
            "summaries": output.get("summaries", []),
            "citations": output.get("citations", []),
            "hypothesis": output.get("hypothesis", ""),
            "report": output.get("report", {}),
        },
    }

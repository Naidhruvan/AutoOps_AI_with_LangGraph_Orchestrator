from fastapi import FastAPI
from app.agents.orchestrator import AutoOpsEngine

app = FastAPI()
engine = AutoOpsEngine()

@app.post("/run-onboarding")
async def run_workflow(data: dict):
    # Initialize EVERY key to prevent Undefined errors
    initial_state = {
        "input_data": data,
        "plan": [],
        "current_step": 0,
        "results": [],
        "retry_count": {},
        "status": "active",
        "audit_trail": [],
        "confidence_score": 0.9
    }
    # Safety limit: 50 steps is plenty for a 3-step workflow
    return engine.app.invoke(initial_state, {"recursion_limit": 50})
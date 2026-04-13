from fastapi import APIRouter, Depends
from app.api.endpoints.auth import oauth2_scheme
from typing import List, Optional

router = APIRouter()

@router.get("/")
async def list_workflows(token: str = Depends(oauth2_scheme)):
    return {
        "workflows": [
            {"id": "wf-1", "name": "Welcome Workflow", "status": "active", "steps_count": 3}
        ]
    }

@router.post("/")
async def create_workflow(token: str = Depends(oauth2_scheme), name: str = "New Workflow"):
    return {"id": "wf-new", "name": name, "status": "draft", "steps": []}

@router.get("/{workflow_id}")
async def get_workflow(workflow_id: str, token: str = Depends(oauth2_scheme)):
    return {
        "id": workflow_id,
        "name": "Workflow",
        "status": "active",
        "steps": [
            {"id": "step-1", "type": "trigger", "config": {}},
            {"id": "step-2", "type": "action", "config": {"provider": "claude"}}
        ]
    }

@router.put("/{workflow_id}")
async def update_workflow(workflow_id: str, token: str = Depends(oauth2_scheme), name: str = None):
    return {"id": workflow_id, "name": name or "Updated Workflow"}

@router.delete("/{workflow_id}")
async def delete_workflow(workflow_id: str, token: str = Depends(oauth2_scheme)):
    return {"deleted": True, "id": workflow_id}

@router.post("/{workflow_id}/run")
async def run_workflow(workflow_id: str, token: str = Depends(oauth2_scheme)):
    return {"run_id": "run-1", "workflow_id": workflow_id, "status": "running"}

@router.get("/{workflow_id}/runs")
async def list_runs(workflow_id: str, token: str = Depends(oauth2_scheme)):
    return {"runs": [{"id": "run-1", "status": "completed", "created_at": "2024-01-01T00:00:00Z"}]}

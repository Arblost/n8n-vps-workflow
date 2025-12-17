from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
import os
from workflow_engine import WorkflowEngine, WorkflowDefinition, WorkflowExecution

app = FastAPI(title="FastMCP Cloud Workflow Engine")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = WorkflowEngine()

# Add a sample workflow
sample_workflow = WorkflowDefinition(
    id="sample-1",
    name="Sample Workflow",
    steps=[
        {"id": "s1", "type": "log", "name": "Start", "params": {"message": "Workflow started"}},
        {"id": "s2", "type": "delay", "name": "Wait a bit", "params": {"seconds": 2}},
        {"id": "s3", "type": "http_request", "name": "Fetch API", "params": {"method": "GET", "url": "https://jsonplaceholder.typicode.com/todos/1"}},
        {"id": "s4", "type": "log", "name": "End", "params": {"message": "Workflow finished"}}
    ]
)
engine.register_workflow(sample_workflow)


@app.get("/api/workflows", response_model=list[WorkflowDefinition])
def list_workflows():
    return engine.get_workflows()

@app.post("/api/workflows")
def create_workflow(workflow: WorkflowDefinition):
    engine.register_workflow(workflow)
    return workflow

@app.post("/api/workflows/{workflow_id}/execute")
def execute_workflow(workflow_id: str, background_tasks: BackgroundTasks):
    execution_id = str(uuid.uuid4())
    # Run synchronously for now to keep it simple, or user BackgroundTasks for async
    # For this simple demo, we'll run it synchronously so we return the result immediately 
    # if it's fast, but ideally this should be a background task.
    # We will use the proper async pattern for "real" app feel.
    
    # background_tasks.add_task(engine.run_workflow, workflow_id, execution_id)
    # return {"execution_id": execution_id, "status": "queued"}

    # Running sync for instant feedback in this MVP
    try:
        execution = engine.run_workflow(workflow_id, execution_id)
        return execution
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/executions/{execution_id}", response_model=WorkflowExecution)
def get_execution(execution_id: str):
    execution = engine.get_execution(execution_id)
    if not execution:
        raise HTTPException(status_code=404, detail="Execution not found")
    return execution

# Serve static files
os.makedirs("static", exist_ok=True)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

import logging
import time
import requests
from typing import List, Dict, Any, Optional
from pydantic import BaseModel

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class WorkflowStep(BaseModel):
    id: str
    type: str  # e.g., "http_request", "log", "delay"
    name: str
    params: Dict[str, Any] = {}

class WorkflowDefinition(BaseModel):
    id: str
    name: str
    steps: List[WorkflowStep]

class StepResult(BaseModel):
    step_id: str
    status: str  # "success", "error"
    output: Any
    error: Optional[str] = None
    duration: float

class WorkflowExecution(BaseModel):
    id: str
    workflow_id: str
    status: str  # "running", "completed", "failed"
    results: List[StepResult] = []
    start_time: float
    end_time: Optional[float] = None

class WorkflowEngine:
    def __init__(self):
        self.workflows: Dict[str, WorkflowDefinition] = {}
        self.executions: Dict[str, WorkflowExecution] = {}

    def register_workflow(self, workflow: WorkflowDefinition):
        self.workflows[workflow.id] = workflow
        logger.info(f"Registered workflow: {workflow.name} ({workflow.id})")

    def execute_step(self, step: WorkflowStep, context: Dict[str, Any]) -> StepResult:
        start_time = time.time()
        try:
            output = None
            if step.type == "log":
                message = step.params.get("message", "")
                logger.info(f"[Workflow Log] {message}")
                output = {"message": message}
            
            elif step.type == "delay":
                seconds = step.params.get("seconds", 1)
                time.sleep(seconds)
                output = {"waited": seconds}

            elif step.type == "http_request":
                method = step.params.get("method", "GET").upper()
                url = step.params.get("url")
                headers = step.params.get("headers", {})
                json_body = step.params.get("json", None)
                
                if not url:
                    raise ValueError("URL is required for http_request")

                response = requests.request(method, url, headers=headers, json=json_body)
                output = {
                    "status_code": response.status_code,
                    "text": response.text,
                    "json": response.json() if response.headers.get("content-type") == "application/json" else None
                }
            
            else:
                raise ValueError(f"Unknown step type: {step.type}")

            duration = time.time() - start_time
            return StepResult(step_id=step.id, status="success", output=output, duration=duration)

        except Exception as e:
            duration = time.time() - start_time
            logger.error(f"Error executing step {step.id}: {str(e)}")
            return StepResult(step_id=step.id, status="error", output=None, error=str(e), duration=duration)

    def run_workflow(self, workflow_id: str, execution_id: str) -> WorkflowExecution:
        if workflow_id not in self.workflows:
             raise ValueError(f"Workflow {workflow_id} not found")

        workflow = self.workflows[workflow_id]
        execution = WorkflowExecution(
            id=execution_id,
            workflow_id=workflow_id,
            status="running",
            start_time=time.time()
        )
        self.executions[execution_id] = execution
        
        context = {} # Future: Pass data between steps

        # Run steps
        for step in workflow.steps:
            result = self.execute_step(step, context)
            execution.results.append(result)
            if result.status == "error":
                execution.status = "failed"
                execution.end_time = time.time()
                return execution
        
        execution.status = "completed"
        execution.end_time = time.time()
        return execution

    def get_execution(self, execution_id: str) -> Optional[WorkflowExecution]:
        return self.executions.get(execution_id)

    def get_workflows(self) -> List[WorkflowDefinition]:
        return list(self.workflows.values())

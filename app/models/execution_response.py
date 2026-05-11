from pydantic import BaseModel


class ExecutionResponse(BaseModel):
    stdout: str
    stderr: str
    exit_code: int
    execution_time: float
    status: str
from fastapi import APIRouter

from app.models.execution import ExecutionRequest
from app.models.execution_response import ExecutionResponse

from app.services.docker_executor import execute_python_docker

router = APIRouter()


@router.post(
    "/execute",
    response_model=ExecutionResponse
)
def execute_code(payload: ExecutionRequest):

    if payload.language.lower() != "python":

        return {
            "stdout": "",
            "stderr": "Only Python supported currently",
            "exit_code": -1,
            "execution_time": 0,
            "status": "error"
        }

    result = execute_python_docker(
        code=payload.code,
        stdin=payload.stdin
    )

    return result
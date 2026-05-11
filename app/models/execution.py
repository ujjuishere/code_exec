from pydantic import BaseModel
from typing import Optional


class ExecutionRequest(BaseModel):
    language: str
    code: str
    stdin: Optional[str] = ""
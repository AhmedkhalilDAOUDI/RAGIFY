"""Validated HTTP inputs."""

from pydantic import BaseModel, Field


class Credentials(BaseModel):
    username: str
    password: str


class QueryRequest(BaseModel):
    question: str
    mode: str = "graphrag"
    top_k: int = Field(default=8, strict=True)
    candidates: int = Field(default=40, strict=True)
    research: bool = False

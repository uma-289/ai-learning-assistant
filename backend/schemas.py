"""Describes the shape of the data that the API accepts."""

from typing import Literal

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(max_length=20000)


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=1000)
    history: list[Message] = Field(default_factory=list, max_length=20)
    style: Literal["Simple", "Detailed", "Exam"] = "Simple"


class StudyRequest(BaseModel):
    task: Literal["summary", "mcq", "short", "notes", "explain"]
    document: str
    topic: str = Field(default="", max_length=200)
    count: int = Field(default=5, ge=1, le=15)
    first_page: int = Field(default=1, ge=1)
    last_page: int = Field(default=80, ge=1)
from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    role: str


class RequestCreate(BaseModel):
    title: str
    description: str
    user_id: int


class StateChange(BaseModel):
    new_state: str

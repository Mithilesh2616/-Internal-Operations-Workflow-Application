import enum
from sqlalchemy import Column, Integer, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class UserRole(enum.Enum):
    requester = "requester"
    reviewer = "reviewer"
    executor = "executor"
    observer = "observer"


class RequestState(enum.Enum):
    draft = "draft"
    review = "review"
    approved = "approved"
    rejected = "rejected"
    in_progress = "in_progress"
    completed = "completed"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)

    requests = relationship("Request", back_populates="creator")


class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    state = Column(Enum(RequestState), default=RequestState.draft)

    created_by = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User", back_populates="requests")

import uuid
from sqlalchemy import Column, String, Text, Boolean, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship
from fastapi_users.db import SQLAlchemyBaseUserTableUUID


class Base(DeclarativeBase):
    pass


class User(SQLAlchemyBaseUserTableUUID, Base):
    __tablename__ = "users"

    is_admin = Column(Boolean, default=False)

    tasks = relationship(
        "Task",
        back_populates="user",
        cascade="all, delete-orphan"
    )


class Task(Base):
    __tablename__ = "tasks"

    id = Column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    title = Column(String, nullable=False)
    description = Column(Text)
    completed = Column(Boolean, default=False)

    user_id = Column(
        String(36),
        ForeignKey("users.id"),
        nullable=False
    )

    user = relationship("User", back_populates="tasks")

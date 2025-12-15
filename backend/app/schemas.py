from pydantic import BaseModel
from fastapi_users import schemas
import uuid

class TaskCreate(BaseModel):
    title: str
    description: str | None = None

class UserRead(schemas.BaseUser[uuid.UUID]):
    pass

class UserCreate(schemas.BaseUserCreate):
    pass

class UserUpdate(schemas.BaseUserUpdate):
    pass
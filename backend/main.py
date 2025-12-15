from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid
from app.db import get_async_session, create_db_and_tables
from app.models import Task, User
from app.schemas import TaskCreate, UserRead, UserCreate
from app.users import (
    auth_backend,
    current_active_user,
    fastapi_users,
    admin_required,
)

# -------------------------------------------------
# App lifespan
# -------------------------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

# -------------------------------------------------
# CORS
# -------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# Auth routes
# -------------------------------------------------

app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["auth"],
)

app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["auth"],
)

# -------------------------------------------------
# Internal / Admin
# -------------------------------------------------

@app.post("/internal/make-admin/{user_id}", tags=["internal"])
async def make_admin(
    user_id: str,
    admin: User = Depends(admin_required),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.is_admin = True
    await session.commit()

    return {"message": f"{user.email} is now admin"}

# -------------------------------------------------
# Task routes
# -------------------------------------------------

@app.post("/tasks", tags=["tasks"])
async def create_task(
    task_data: TaskCreate,
    user: User = Depends(current_active_user),
    session: AsyncSession = Depends(get_async_session),
):
    task = Task(
        user_id=str(user.id),  # UUID → str
        title=task_data.title,
        description=task_data.description,
    )

    session.add(task)
    await session.commit()
    await session.refresh(task)

    return task


@app.get("/tasks", tags=["tasks"])
async def get_my_tasks(
    user: User = Depends(current_active_user),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(
        select(Task).where(Task.user_id == str(user.id))  # ✅ UUID → str
    )
    return result.scalars().all()


@app.delete("/tasks/{task_id}", tags=["tasks"])
async def delete_task(
    task_id: str,
    user: User = Depends(current_active_user),
    session: AsyncSession = Depends(get_async_session),
):
    # 1️⃣ Convert task_id string → UUID
    try:
        task_uuid = uuid.UUID(task_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid task ID")

    # 2️⃣ Fetch task using UUID
    result = await session.execute(
        select(Task).where(Task.id == task_uuid)
    )
    task = result.scalars().first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # 3️⃣ Ownership check (UUID ↔ UUID)
    if task.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="Not allowed to delete this task",
        )

    # 4️⃣ Delete
    await session.delete(task)
    await session.commit()

    return {"success": True, "message": "Task deleted successfully"}

# -------------------------------------------------
# Admin routes
# -------------------------------------------------

@app.get("/admin/tasks", tags=["admin"])
async def admin_get_all_tasks(
    admin: User = Depends(admin_required),
    session: AsyncSession = Depends(get_async_session),
):
    result = await session.execute(select(Task))
    return result.scalars().all()

# -------------------------------------------------
# User routes
# -------------------------------------------------

@app.get("/users/me", tags=["users"])
async def read_current_user(
    user: User = Depends(current_active_user),
):
    return {
        "id": str(user.id),
        "email": user.email,
        "is_admin": user.is_admin,
    }





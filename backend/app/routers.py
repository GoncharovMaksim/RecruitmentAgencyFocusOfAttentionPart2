from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from . import crud
from .database import get_db, Base, engine
from .deps import require_token
from .models import TaskStatus
from .schemas import TaskCreate, TaskUpdate, TaskOut


# Create tables if not exist (simple approach for demo; migrations are bonus)
Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=TaskOut, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_token)])
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    task = crud.create_task(db, title=payload.title, description=payload.description, status=payload.status)
    return task


@router.get("/", response_model=list[TaskOut])
def list_tasks(status: Optional[TaskStatus] = Query(default=None), db: Session = Depends(get_db)):
    tasks = crud.list_tasks(db, status=status)
    return tasks


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=TaskOut, dependencies=[Depends(require_token)])
def update_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    updated = crud.update_task(db, task=task, title=payload.title, description=payload.description, status=payload.status)
    return updated


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_token)])
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    crud.delete_task(db, task=task)
    return None



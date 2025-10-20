from typing import Iterable, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Task, TaskStatus


def create_task(db: Session, *, title: str, description: Optional[str], status: TaskStatus) -> Task:
    task = Task(title=title, description=description, status=status)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def list_tasks(db: Session, *, status: Optional[TaskStatus] = None) -> Iterable[Task]:
    stmt = select(Task)
    if status is not None:
        stmt = stmt.where(Task.status == status)
    return db.scalars(stmt).all()


def get_task(db: Session, task_id: int) -> Optional[Task]:
    return db.get(Task, task_id)


def update_task(
    db: Session,
    *,
    task: Task,
    title: Optional[str] = None,
    description: Optional[str] = None,
    status: Optional[TaskStatus] = None,
) -> Task:
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if status is not None:
        task.status = status
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, *, task: Task) -> None:
    db.delete(task)
    db.commit()



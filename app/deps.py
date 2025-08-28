from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from .database import get_db
from .auth import get_current_user
from . import models

def db_session() -> Session:
    # Alias to keep import sites clear
    return next(get_db())

def ensure_task_owner(task: models.Task, user: models.User):
    if task.owner_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not permitted to access this resource")

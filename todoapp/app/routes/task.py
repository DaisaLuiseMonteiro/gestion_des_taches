from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.task_schema import TodoCreate, TaskPatch
from models.task_model import Task
from models.user_model import User
from utils.dependencies import get_current_user
import uuid
from datetime import datetime


router_create_task= APIRouter()
router_update_task= APIRouter()
router_delete_task= APIRouter()
router_get_task= APIRouter()


@router_create_task.post('/todo',
    status_code=status.HTTP_201_CREATED,
    summary= "creation d'une tache",
    description= "cette route permet de créer une tache",
)
def create(task: TodoCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
   new_task = Task(
        id=str(uuid.uuid4()),
        title=task.title,
        description=task.description,
        status_task=task.status_task,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        user_id=current_user.id  
    )
    
   db.add(new_task)
   db.commit()
   db.refresh(new_task)
    
   return new_task

@router_get_task.get('/todos/get',
    status_code= status.HTTP_200_OK,
    summary= "liste des taches",
    description= "cette route permet de lister les taches d'un user connecte"
    )
def list_todo(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    tasks = db.query(Task).filter(Task.user_id == current_user.id).all()
    
    return [
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "status": t.status_task,
            "created_at": t.created_at,
            "updated_at": t.updated_at
        }
        for t in tasks
    ]
@router_update_task.patch('/todos/{id}/partial_update',
                          status_code=status.HTTP_200_OK,
                          summary="Modification partielle d'une tâche",
                          description="Met à jour certains champs d'une tâche (nécessite authentification)")
def update_task(id: str, task_update: TaskPatch,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(
        Task.id == id,
        Task.user_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tâche non trouvée ou vous n'êtes pas autorisé"
        )

    update_data = task_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task) 
    return task
   
    
@router_delete_task.delete('/todos/{id}/delete',
    status_code= status.HTTP_200_OK,
    summary= "suppression d'une tache",
    description= "cette route permet de supprimer une tache"
)
def delete_task(id: str,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == id, Task.user_id == current_user.id).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tâche non trouvée"
        )

    db.delete(task)
    db.commit()

    return {"message": "Tâche supprimée avec succès"}
from pydantic import BaseModel,Field, EmailStr
from enum import Enum
# from datetime import datetime
from typing import Optional

class Status_task(str, Enum):
    activate   = "activate"
    pending  = "pending"
    terminate  = "terminate"
    update= "updated"

class TodoCreate(BaseModel):
    title:str 
    description: str
    status_task: Optional[Status_task]

class TaskPatch(BaseModel):
    title:Optional[str ]= None
    description: Optional[str]= None  
    status_task: Optional[Status_task] = None  


class TaskPut(BaseModel):
    nom:str 
    email: EmailStr
    mot_de_pass : str
    tel : int   


from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    nom:str 
    email: EmailStr
    mot_de_pass : str
    tel : int

class UserLogin(BaseModel):
    email: EmailStr
    mot_de_pass: str  

class UserPatch(BaseModel):
    nom:Optional[str] 
    email: Optional[EmailStr]
    tel : Optional[int]   

class UserPut(BaseModel):
    nom:str 
    email: EmailStr
    mot_de_pass : str
    tel : int    

class ChangePassword(BaseModel):
    old_password: str
    new_password: str 

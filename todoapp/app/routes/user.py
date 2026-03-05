from fastapi import APIRouter, HTTPException, status, Depends, Request
from sqlalchemy.orm import Session
from database import get_db
from utils.security import hash_password, verify_password, create_refresh_token, create_access_token
from utils.validator import email_exists, get_user_by_email
from schemas.user_schema import UserCreate, UserLogin, UserPut, UserPatch, ChangePassword
from models.user_model import User
from utils.dependencies import get_current_user


router_register= APIRouter()
router_login=   APIRouter()
router_update_user=   APIRouter()
router_update_new_user=   APIRouter()
router_delete_user=   APIRouter()
router_get_user=   APIRouter()
router_change_password= APIRouter()
router_debug=APIRouter()


@router_register.post('/auth/register',
    status_code= status.HTTP_201_CREATED,
    summary= "creation d'un utilisateur",
    description= "cette route permet de créer un utilisateur"
)
def register(user: UserCreate, db: Session = Depends(get_db)):
    
    if email_exists(db, user.email):
        return {"message":"Cet email est déjà utilisé"}
    
    # hasher password
    hashed = hash_password(user.mot_de_pass)

    new_user = User(
        name=user.nom,
        email=user.email,
        password=hashed,
        tel=user.tel
    )
    
    # enregistre en bd
    db.add(new_user)
    db.commit()
    db.refresh(new_user)        

    return{
        "message":"Votre compte a été créé avec succès",
        "user_id": new_user.id,
        "email": new_user.email
    }

@router_get_user.get('/users',
    status_code= status.HTTP_200_OK,
    summary= "liste des users",
    description= "cette route permet de lister tous les utilisateurs"
)
def list_users(db: Session = Depends(get_db)):

    users = db.query(User).all()
    return [
        {
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "tel": u.tel
        }
        for u in users
    ]
@router_login.post('/auth/login',
    status_code= status.HTTP_200_OK,
    summary= "connexion d'un utilisateur",
    description= 'cette route permet la connexion dun utilisateur'
)
def login(user: UserLogin, db: Session = Depends(get_db)):
    # Vérifier si l'utilisateur existe
    if not email_exists(db, user.email):
        return {"message": "Email ou mot de passe incorrect"}
    
    db_user = get_user_by_email(db, user.email)
    if not verify_password(user.mot_de_pass, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
        )

    data = {'sub': db_user.email, 'user_id': db_user.id}
    access_token = create_access_token(data)
    refresh_token = create_refresh_token(data)
    
    return{

        "message": "connexion réussie",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"        
    }

@router_debug.get("/debug",         
                  status_code=status.HTTP_200_OK,
                  )

async def debug(request: Request, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return dict(request.headers)

@router_update_user.patch('/user/{id}/partial_update',
                          status_code=status.HTTP_200_OK,
                          summary="Mise à jour partielle d'un utilisateur",
                          description="Modifie seulement les champs email, tel , nom"
                          )

def update_user_patch(id: str,user_data: UserPatch,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)
):
    if current_user.id != id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous ne pouvez modifier que votre propre profil"
        )

    update_data = user_data.dict(exclude_unset=True)

    if "email" in update_data:
        existing = db.query(User).filter(User.email == update_data["email"], User.id != id).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cet email est déjà utilisé"
            )
    for field, value in update_data.items():
        setattr(current_user, field, value)

    db.commit()
    db.refresh(current_user)

    return {
        "message": "Profil mis à jour avec succès",
        "user": {
            "id": current_user.id,
            "name": current_user.name,
            "email": current_user.email,
            "tel": current_user.tel
        }
    }

@router_update_new_user.put('/user/{id}/update',
    status_code= status.HTTP_200_OK,
    summary= "modification complète d'un utilisateur",
    description= "cette route permet de modifier complètement un utilisateur"
)
def update_user(user: UserPut):
    return{
        "message":"Modification réussie",
        "data": user    
    }

@router_delete_user.delete('/user/{id}/delete',
    status_code= status.HTTP_200_OK,
    summary= "suppression d'un utilisateur",
    description= "cette route permet de supprimer un utilisateur"
)
def delete_user():
    return{
        "message":"Votre compte a été supprimé avec succès",
    }

@router_change_password.post('/change-password',
                             status_code=status.HTTP_200_OK,
                             summary="Changer le mot de passe",
                             description="Permet de changer son mot de passe")
def change_password(passwords: ChangePassword,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    if not verify_password(passwords.old_password, current_user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ancien mot de passe incorrect"
        )
    hashed_new = hash_password(passwords.new_password)
    current_user.password = hashed_new
    db.commit()

    return {"message": "Mot de passe modifié avec succès"}
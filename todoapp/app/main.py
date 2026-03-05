from fastapi import FastAPI
from utils.dependencies import  get_current_user
# from utils.dependencies import oauth2_scheme, get_current_user

from fastapi.openapi.utils import get_openapi
app= FastAPI()
# Route pour la racine "/"
@app.get("/")
async def root():
    return {
        "message": "Bienvenue sur l'API de todo_list",
        "author": "Daisa",
        "email": "daisa@gmil.com",
        "instruction": "organisez vos taches"
    }


from routes.user import router_register as router_register
from routes.user import router_change_password as router_change_password
from routes.user import router_login as router_login
from routes.user import router_update_user as router_update_user
from routes.user import router_delete_user as router_delete_user
from routes.task import router_create_task as router_create_task
from routes.task import router_get_task as router_get_task
from routes.task import router_update_task as router_update_task
from routes.task import router_delete_task as router_delete_task
from routes.user import router_get_user as router_get_user
from routes.user import router_debug as router_debug


# include
app.include_router(router_create_task)
app.include_router(router_change_password)
app.include_router(router_register)
app.include_router(router_login)
app.include_router(router_update_task)
app.include_router(router_update_user)
app.include_router(router_get_task)
app.include_router(router_delete_task)
app.include_router(router_delete_user)
app.include_router(router_get_user)
app.include_router(router_debug)


# models
from database import engine
from models import user_model
from models import task_model
from models import RefreshToken

# # configuration
# def custom_openapi():
#     if app.openapi_schema:
#         return app.openapi_schema
    
#     openapi_schema = get_openapi(
#         title="TodoList API",
#         version="1.0.0",
#         description="API de gestion de tâches avec authentification",
#         routes=app.routes,
#     )
    
#     # Ajoute le schéma de sécurité pour Swagger
#     openapi_schema["components"]["securitySchemes"] = {
#         "BearerAuth": {
#             "type": "http",
#             "scheme": "bearer",
#             "bearerFormat": "JWT",
#             "description": "Collez votre token JWT ici (ex: 'bearer eyJhbGciOiJ...')"
#         }
#     }
    
#     # Applique la sécurité à toutes les routes (optionnel)
#     for path in openapi_schema["paths"].values():
#         for operation in path.values():
#             operation.setdefault("security", [{"BearerAuth": []}])
    
#     app.openapi_schema = openapi_schema
#     return app.openapi_schema

# app.openapi = custom_openapi

from fastapi import FastAPI
from omuz.routers import router as omuz_router
from auth.routers import router as auth_router
from fastapi.openapi.utils import get_openapi



app = FastAPI()

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }

    openapi_schema["security"] = [{"BearerAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi


app.include_router(router=auth_router)
app.include_router(router=omuz_router)


if __name__ == '__main__':
    import sys
    if 'createsuperuser' in sys.argv:
        from omuz.models import User
        from passlib.hash import pbkdf2_sha256
        su = User(

            full_name       = 'admin',
            phone_number    = 'admin',
            password        = pbkdf2_sha256.hash('admin'),
            is_superuser    = True
        )
        from db.db import SessionLocal
        session = SessionLocal()
        session.add(su)
        session.commit()
        print(f'phone: admin; password: admin')
    
    
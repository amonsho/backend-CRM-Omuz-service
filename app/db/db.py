from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from settings import conf


DATABBASE_URL = f"sqlite:///{conf.DATABASE_NAME}"

engine          = create_engine(DATABBASE_URL)
SessionLocal    = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
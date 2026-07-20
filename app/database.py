from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#URL de conexão com o banco de dados PostgreSQL
DATABASE_URL = "postgresql://postgres:SUA_SENHA@postgres-service:5432/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db #Tenta retornar a sessão do banco de dados
    finally:
        db.close() 
           
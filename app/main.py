from fastapi import FastAPI
from routers.alunos import router as router_alunos
from models import Base
from database import engine

Base.metadata.create_all(bind=engine)  # Cria as tabelas no banco de dados
app = FastAPI() # instancia do FastAPI
app.include_router(router_alunos) #inclui o router de alunos

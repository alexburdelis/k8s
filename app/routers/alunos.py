import os
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import schemas.alunos as schemas
import crud # Ajustado o import

router = APIRouter()

# Configuração de Logs
logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)

@router.get("/")
async def root():
    return {"mensagem": "Dentro de alunos"}    

@router.get("/app_version")
async def get_app_version():
    return {"app_version": os.getenv("APP_VERSION")} 

@router.get("/teste_logs")
async def teste_logs():    
    logging.info('This is an info message')
    logging.error('%s raised an error', 'MARCIO')   
    return {"mensagem": "Logs gerados no terminal"}

@router.post("/alunos", response_model=schemas.AlunoRead)
def cria_alunos(aluno: schemas.AlunoCreate, db: Session = Depends(get_db)):
    try:
       
        aluno_data = aluno.model_dump() 
        return crud.create_aluno(db, aluno_data)
    except Exception as e:
        logging.error(f"Erro ao criar aluno: {e}")
        raise HTTPException(status_code=500, detail="Erro interno ao criar aluno")

@router.get("/alunos", response_model=List[schemas.AlunoRead])
def get(db: Session = Depends(get_db)):
    return crud.get_alunos(db)
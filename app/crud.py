from sqlalchemy.orm import Session
from models import Aluno

def get_alunos(db: Session):
    return db.query(Aluno).all() # registro dos alunos

def create_aluno(db: Session, aluno_data: dict):
    aluno = Aluno(**aluno_data) #** faz unpacking do dicionário para os atributos do modelo Aluno
    db.add(aluno)
    db.commit()
    db.refresh(aluno)
    return aluno


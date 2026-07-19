from pydantic import BaseModel

class AlunosSchema(BaseModel):    
    nome: str
    idade: int
    cidade: str

class AlunoCreate(AlunosSchema): #criar aluno
    pass 

class AlunoRead(AlunosSchema): #ler aluno
    id: int

    class Config:
        from_attributes = True
        

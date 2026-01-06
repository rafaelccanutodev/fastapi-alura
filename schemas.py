from pydantic import BaseModel, Field


class estudanteBase(BaseModel):
    nome: str
    idade: int


class EstudanteCreate(estudanteBase):
    pass 

class EstudanteResponse(estudanteBase):
    id: int
    class Config:
        from_attributes = True


class MatriculaBase(BaseModel):
    estudante_id: int
    nome_disciplina: str

class MatriculaCreate(MatriculaBase):
    pass

class MatriculaResponse(MatriculaBase):
    id: int
    class Config:
        from_attributes = True



from sqlalchemy import \
column, Integer, String,ForeignKey
from database import Base


class estudante(Base):
    __tablename__ = "estudantes"
    id = column(Integer, primary_key=True, index=True)
    nome = column(String(100), nullable=False, index=True)
    idade = column(Integer)

class matricula(Base):
    __tablename__ = "matriculas"
    id = column(Integer, primary_key=True, index=True)
    estudante_id = column(Integer, ForeignKey("estudantes.id"))
    nome_disciplina = column(String(100), nullable=False)

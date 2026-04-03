
from sqlalchemy import URL

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, String, Integer

#url_object = URL.create()
engine = create_engine(
    "mssql+pymssql://app_Colaboradores:base!colab@BRMANM0WEB41:1433/svcman_testsam"
    )

Base = declarative_base()


class Teste(Base):
    __tablename__= "teste"

    titulo = Column(String,primary_key=True)
    genero = Column(String,nullable=False)
    ano = Column(Integer,nullable=False)

    def __repr__(self):
        return f"Titulo={self.titulo} | ano={self.ano}"

tabela = Teste()
print(tabela)
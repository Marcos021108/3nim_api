from pydantic import BaseModel
class ProdutoBase(BaseModel):
    nome: str
    preco: float
    quantidade: int
class ProdutoCreate(ProdutoBase):
    pass
class ProdutoResponse(ProdutoBase):
    id: int

    class Config:
         from_attributes = True 

from pydantic import BaseModel
class LivrosBase(BaseModel):
    titulo: str
    autor: str
    ano_de_publicacao: int
    preco: int
class LivrosBase(LivrosBase):
    pass
class LivrosResponse(LivrosBase):
    id: int

    class Config:
         from_attributes = True 
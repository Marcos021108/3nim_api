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

class LivrosBase(BaseModel):
    titulo: str
    autor: str
    ano_de_publicacao: int
    preco: float
    quantidade: int
class LivrosCreate(LivrosBase):
    pass
class LivrosResponse(LivrosBase):
    id: int

    class Config:
         from_attributes = True 
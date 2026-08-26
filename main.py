from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import ProdutoDB
from schemas import ProdutoCreate, ProdutoResponse
from schemas import LivrosCreate, LivrosResponse
from models import LivrosDB

app = FastAPI()

@app.on_event("startup")
def criar_tabelas():
    Base.metadata.create_all(bind=engine)

@app.get('/produtos', response_model=list[ProdutoResponse])
def listar_produtos(db: Session = Depends(get_db)):
    return db.query(ProdutoDB).all()
@app.post('/produtos', response_model=ProdutoResponse, status_code=201)
def criar_produto(produto: ProdutoCreate, db: Session = Depends(get_db)):
    novo_produto = ProdutoDB(**produto.dict())
    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)
    return novo_produto

@app.get('/produtos/{produto_id}', response_model=ProdutoResponse)
def obter_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(ProdutoDB).filter(ProdutoDB.id == produto_id).first()
    if produto is None:
        raise HTTPException(status_code=404, detail='Produto não encontrado')
    return produto

@app.delete('/produtos/{produto_id}', status_code=204)
def remover_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.query(ProdutoDB).filter(ProdutoDB.id == produto_id).first()
    if produto is None:
        raise HTTPException(status_code=404, detail='Produto não encontrado') 
    db.delete(produto)
    db.commit()
    
@app.put('/produtos/{produto_id}', response_model=ProdutoResponse)
def atualizar_produto(produto_id: int, dados: ProdutoCreate, db: Session = Depends(get_db)):
    produto = db.query(ProdutoDB).filter(ProdutoDB.id == produto_id).first()
    if produto is None:
       raise HTTPException(status_code=404, detail='Produto não encontrado')
    produto.nome = dados.nome
    produto.preco = dados.preco
    produto.quantidade = dados.quantidade
    db.commit()
    db.refresh(produto)
    return produto

@app.get('/Livros', response_model=list[LivrosResponse])
def listar_Livros(db: Session = Depends(get_db)):
    return db.query(LivrosDB).all()

@app.post('/Livros', response_model=LivrosResponse, status_code=201)
def criar_Livros(Livros: LivrosCreate, db: Session = Depends(get_db)):
    novo_Livros = LivrosDB(**Livros.dict())
    db.add(novo_Livros)
    db.commit()
    db.refresh(novo_Livros)
    return novo_Livros

@app.get('/Livros/{Livros_id}', response_model=LivrosResponse)
def obter_Livros(Livros_id: int, db: Session = Depends(get_db)):
    Livros = db.query(LivrosDB).filter(LivrosDB.id == Livros_id).first()
    if Livros is None:
        raise HTTPException(status_code=404, detail='Livro não encontrado')
    return Livros

@app.delete('/Livros/{Livros_id}', status_code=204)
def remover_Livros(Livros_id: int, db: Session = Depends(get_db)):
    Livros = db.query(LivrosDB).filter(LivrosDB.id == Livros_id).first()
    if Livros is None:
        raise HTTPException(status_code=404, detail='Livro não encontrado') 
    db.delete(Livros)
    db.commit()
    
@app.put('/Livros/{Livros_id}', response_model=LivrosResponse)
def atualizar_Livros(Livros_id: int, dados: LivrosCreate, db: Session = Depends(get_db)):
    Livros = db.query(LivrosDB).filter(LivrosDB.id == Livros_id).first()
    if Livros is None:
       raise HTTPException(status_code=404, detail='Livro não encontrado')
    Livros.titulos = dados.titulo
    Livros.autor = dados.autor
    Livros.ano_de_publicacao = dados.ano_de_publicacao
    Livros.preco = dados.preco
    Livros.quantidade = dados.quantidade
    db.commit()
    db.refresh(Livros)
    return Livros
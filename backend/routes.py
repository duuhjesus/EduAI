from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Empresa
from schemas import EmpresaCreate, Login, Token
from auth import gerar_hash, verificar_senha, criar_token

router = APIRouter()


@router.get("/status")
def status():
    return {
        "api": "EduAI",
        "online": True
    }


@router.post("/cadastro")
def cadastro(empresa: EmpresaCreate, db: Session = Depends(get_db)):

    existe = db.query(Empresa).filter(
        Empresa.email == empresa.email
    ).first()

    if existe:
        raise HTTPException(
            status_code=400,
            detail="E-mail já cadastrado."
        )

    nova_empresa = Empresa(
        nome=empresa.nome,
        email=empresa.email,
        senha=gerar_hash(empresa.senha)
    )

    db.add(nova_empresa)
    db.commit()
    db.refresh(nova_empresa)

    return {
        "mensagem": "Empresa cadastrada com sucesso!"
    }


@router.post("/login", response_model=Token)
def login(login: Login, db: Session = Depends(get_db)):

    empresa = db.query(Empresa).filter(
        Empresa.email == login.email
    ).first()

    if not empresa:
        raise HTTPException(
            status_code=401,
            detail="E-mail ou senha inválidos."
        )

    if not verificar_senha(login.senha, empresa.senha):
        raise HTTPException(
            status_code=401,
            detail="E-mail ou senha inválidos."
        )

    token = criar_token(
        {
            "sub": empresa.email,
            "empresa_id": empresa.id
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/empresas")
def listar_empresas(db: Session = Depends(get_db)):
    empresas = db.query(Empresa).all()

    return empresas

from models import Produto
from schemas import ProdutoCreate

@router.post("/produtos")
def cadastrar_produto(produto: ProdutoCreate, db: Session = Depends(get_db)):

    novo = Produto(
        nome=produto.nome,
        descricao=produto.descricao,
        preco=produto.preco,
        estoque=produto.estoque,
        categoria=produto.categoria,
        empresa_id=1  # Temporário
    )

    db.add(novo)
    db.commit()
    db.refresh(novo)

    return {
        "mensagem": "Produto cadastrado com sucesso!"
    }


@router.get("/produtos")
def listar_produtos(db: Session = Depends(get_db)):
    return db.query(Produto).all()

from fastapi import HTTPException

@router.delete("/produtos/{produto_id}")
def excluir_produto(produto_id: int, db: Session = Depends(get_db)):

    produto = db.query(Produto).filter(
        Produto.id == produto_id
    ).first()

    if not produto:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado"
        )

    db.delete(produto)
    db.commit()

    return {
        "mensagem": "Produto excluído com sucesso!"
    }
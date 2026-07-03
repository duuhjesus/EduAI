from pydantic import BaseModel, EmailStr


# Cadastro de empresa
class EmpresaCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str


# Login
class Login(BaseModel):
    email: EmailStr
    senha: str


# Resposta da API
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProdutoCreate(BaseModel):
    nome: str
    descricao: str
    preco: float
    estoque: int
    categoria: str
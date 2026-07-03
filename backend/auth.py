from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

# Chave secreta (depois vamos mover para um arquivo .env)
SECRET_KEY = "eduai_super_secreta_2026"

# Algoritmo do JWT
ALGORITHM = "HS256"

# Token expira em 60 minutos
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# Criptografia de senha
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# Criptografar senha
def gerar_hash(senha: str):
    return pwd_context.hash(senha)


# Verificar senha
def verificar_senha(senha: str, senha_hash: str):
    return pwd_context.verify(senha, senha_hash)


# Criar Token JWT
def criar_token(dados: dict):
    dados_token = dados.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    dados_token.update({"exp": expire})

    token = jwt.encode(
        dados_token,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token
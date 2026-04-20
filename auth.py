import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

# Carregar as variáveis do arquivo .env para o ambiente
load_dotenv()

# Puxar os valores das variáveis de ambiente
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

# Configuração para criptografia de senha (Hashing)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Função para transformar senha comum em Hash (Segurança)
def gerar_senha_hash(senha):
    return pwd_context.hash(senha)

# Função para verificar se a senha digitada bate com o Hash
def verificar_senha(senha_pura, senha_hash):
    return pwd_context.verify(senha_pura, senha_hash)

# Função para criar o Token JWT (O "Crachá" de acesso)
def criar_token_acesso(dados: dict):
    dados_copia = dados.copy()
    expiracao = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    dados_copia.update({"exp": expiracao})
    token_jwt = jwt.encode(dados_copia, SECRET_KEY, algorithm=ALGORITHM)
    return token_jwt
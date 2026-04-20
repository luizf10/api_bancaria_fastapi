from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional
from datetime import datetime

# Schema para criação de usuário
class UsuarioCreate(BaseModel):
    nome: str
    cpf: str = Field(..., min_length=11, max_length=11)
    senha: str

# Schema que define o que a API mostra sobre o usuário
class UsuarioResponse(BaseModel):
    nome: str
    cpf: str
    saldo: float = 0.0

    class Config:
        from_attributes = True

# Schema para Transações (Saques e Depósitos)
class Transacao(BaseModel):
    tipo: str  # "deposito" ou "saque"
    valor: float = Field(..., gt=0) # gt=0 garante que o valor seja maior que zero
    data: datetime = Field(default_factory=datetime.utcnow)

# Schema para o Login
class LoginData(BaseModel):
    cpf: str
    senha: str
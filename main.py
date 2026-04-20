from fastapi.security import OAuth2PasswordRequestForm
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
import schemas
import auth

app = FastAPI(title="DIO Bank Assíncrono")

# Configuração para o Swagger saber como lidar com o Token JWT
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# BANCO DE DADOS EM MEMÓRIA
db_usuarios = {} 
db_transacoes = {}

# FUNÇÃO DE SEGURANÇA
# Esta função verifica se o Token é válido e diz qual CPF pertence a ele
async def get_usuario_logado(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        cpf: str = payload.get("sub")
        if cpf is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        return cpf
    except JWTError:
        raise HTTPException(status_code=401, detail="Token inválido")

# ROTAS DE ACESSO

@app.post("/cadastro", response_model=schemas.UsuarioResponse)
async def cadastrar_usuario(usuario: schemas.UsuarioCreate):
    if usuario.cpf in db_usuarios:
        raise HTTPException(status_code=400, detail="CPF já cadastrado")
    
    # Criar o usuário no dicionário
    db_usuarios[usuario.cpf] = {
        "nome": usuario.nome, 
        "cpf": usuario.cpf, 
        "senha": auth.gerar_senha_hash(usuario.senha), 
        "saldo": 0.0
    }
    db_transacoes[usuario.cpf] = []
    return db_usuarios[usuario.cpf]

@app.post("/login")
async def login(dados: OAuth2PasswordRequestForm = Depends()):
    usuario = db_usuarios.get(dados.username) 
    
    if not usuario or not auth.verificar_senha(dados.password, usuario["senha"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="CPF ou senha incorretos"
        )
    
    # Gerar o token usando o CPF do usuário
    token = auth.criar_token_acesso(dados={"sub": usuario["cpf"]})
    return {"access_token": token, "token_type": "bearer"}

# ROTAS BANCÁRIAS (PROTEGIDAS PELO TOKEN)

@app.post("/deposito")
async def depositar(transacao: schemas.Transacao, cpf_atual: str = Depends(get_usuario_logado)):
    if transacao.tipo != "deposito":
        raise HTTPException(status_code=400, detail="Tipo inválido. Use 'deposito'.")
    
    db_usuarios[cpf_atual]["saldo"] += transacao.valor
    db_transacoes[cpf_atual].append(transacao.dict())
    
    return {"mensagem": "Depósito realizado", "novo_saldo": db_usuarios[cpf_atual]["saldo"]}

@app.post("/saque")
async def sacar(transacao: schemas.Transacao, cpf_atual: str = Depends(get_usuario_logado)):
    if transacao.tipo != "saque":
        raise HTTPException(status_code=400, detail="Tipo inválido. Use 'saque'.")
    
    # Validação de Saldo
    if db_usuarios[cpf_atual]["saldo"] < transacao.valor:
        raise HTTPException(status_code=400, detail="Saldo insuficiente")
    
    db_usuarios[cpf_atual]["saldo"] -= transacao.valor
    db_transacoes[cpf_atual].append(transacao.dict())
    
    return {"mensagem": "Saque realizado", "novo_saldo": db_usuarios[cpf_atual]["saldo"]}

@app.get("/extrato")
async def exibir_extrato(cpf_atual: str = Depends(get_usuario_logado)):
    return {
        "usuario": db_usuarios[cpf_atual]["nome"],
        "saldo_atual": db_usuarios[cpf_atual]["saldo"],
        "transacoes": db_transacoes[cpf_atual]
    }
from fastapi import FastAPI

# 1. Cria a aplicação
app = FastAPI()

# 2. Cria um "endpoint" na rota principal ("/")
@app.get("/")
def ler_raiz():
    # 3. Retorna um dicionário (o FastAPI o converte para JSON)
    return {"message": "Olá, Mundo!"}
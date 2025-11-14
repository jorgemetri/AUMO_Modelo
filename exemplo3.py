from fastapi import FastAPI
from pydantic import BaseModel

# 1. Defina a "forma" dos seus dados de entrada com Pydantic
class InputData(BaseModel):
    feature_1: float
    feature_2: float
    nome: str

app = FastAPI()

# 2. Use "POST" e receba os dados (item) do tipo "InputData"
@app.post("/prever")
def criar_previsao(dados: InputData):
    # Por enquanto, vamos só ecoar os dados e adicionar um resultado falso
    print(f"Recebido: {dados.nome}")
    
    # 3. Simula uma lógica de modelo
    predicao_falsa = dados.feature_1 + dados.feature_2

    # 4. Retorna o resultado
    return {
        "dados_recebidos": dados,
        "previsao": predicao_falsa
    }
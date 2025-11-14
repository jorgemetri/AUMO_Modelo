from fastapi import FastAPI

app = FastAPI()

# {item_id} é um parâmetro de rota.
# O "int" garante que o FastAPI valide que é um número
@app.get("/items/{item_id}")
def ler_item(item_id: int):
    if item_id == 1:
        return {"item_id": item_id, "descricao": f"Este é o item número {item_id}","msg":"Olá mundo!"}
    elif item_id == 2:
        return {"item_id": item_id, "descricao": f"Este é o item número {item_id}","msg":"Muito bom você entendeu como proceder!"}
    else:
         return {"item_id": item_id, "descricao": f"Este é o item número {item_id}"}
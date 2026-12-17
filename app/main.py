from fastapi import FastAPI

from app.routers import empresa, cliente

app = FastAPI(title="Cafeteria API")

app.include_router(empresa.router)
app.include_router(cliente.router)


@app.get("/")
def raiz():
    return {"mensagem": "Cafeteria API funcionando"}

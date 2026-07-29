from fastapi import FastAPI

app = FastAPI()

@app.get("/clientes")
def ola_mundo():
    return {"messagem": "minha primeira API com FastAPI!"}

@app.get("/")
def ola_mundo():
    return {"messagem": "minha primeira API com FastAPI!"}
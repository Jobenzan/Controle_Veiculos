from fastapi import FastAPI
from database import Base, engine

from models.marca import Marca
from models.veiculo import Veiculo
from models.quilometragem import Quilometragem

from routers.marca import router as marca_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(marca_router)


@app.get("/")
def inicio():
    return {"mensagem": "API de controle de veículos funcionando"}
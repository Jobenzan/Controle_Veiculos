from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.marca import Marca
from schemas.marca import MarcaCreate, MarcaResponse


router = APIRouter(
    prefix="/marcas",
    tags=["Marcas"]
)


@router.post("/", response_model=MarcaResponse)
def criar_marca(marca: MarcaCreate, db: Session = Depends(get_db)):

    nova_marca = Marca(
        nome=marca.nome,
        ativa=marca.ativa
    )

    db.add(nova_marca)
    db.commit()
    db.refresh(nova_marca)

    return nova_marca


@router.get("/", response_model=list[MarcaResponse])
def listar_marcas(db: Session = Depends(get_db)):
    marcas = db.query(Marca).all()
    return marcas


@router.get("/{marca_id}", response_model=MarcaResponse)
def buscar_marca(marca_id: int, db: Session = Depends(get_db)):

    marca = db.query(Marca).filter(Marca.id == marca_id).first()

    if marca is None:
        raise HTTPException(
            status_code=404,
            detail="Marca não encontrada"
        )

    return marca

@router.put("/{marca_id}", response_model=MarcaResponse)
def editar_marca(
    marca_id: int,
    dados: MarcaCreate,
    db: Session = Depends(get_db)
):

    marca = db.query(Marca).filter(Marca.id == marca_id).first()

    if marca is None:
        raise HTTPException(
            status_code=404,
            detail="Marca não encontrada"
        )

    marca.nome = dados.nome
    marca.ativa = dados.ativa

    db.commit()
    db.refresh(marca)

    return marca

@router.delete("/{marca_id}")
def excluir_marca(marca_id: int, db: Session = Depends(get_db)):

    marca = db.query(Marca).filter(Marca.id == marca_id).first()

    if marca is None:
        raise HTTPException(
            status_code=404,
            detail="Marca não encontrada"
        )

    db.delete(marca)
    db.commit()

    return {"mensagem": "Marca excluída com sucesso"}
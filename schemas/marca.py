from pydantic import BaseModel


class MarcaBase(BaseModel):
    nome: str
    ativa: bool = True


class MarcaCreate(MarcaBase):
    pass


class MarcaResponse(MarcaBase):
    id: int

    class Config:
        from_attributes = True
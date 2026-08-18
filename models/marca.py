from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Marca(Base):
    __tablename__ = "marcas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    ativa = Column(Boolean, default=True)
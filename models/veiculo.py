from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Veiculo(Base):
    __tablename__ = "veiculos"

    id = Column(Integer, primary_key=True, index=True)

    modelo = Column(String, nullable=False)

    placa = Column(String, nullable=False, unique=True)

    ano = Column(Integer, nullable=False)

    quilometragem_atual = Column(Integer, default=0)

    marca_id = Column(Integer, ForeignKey("marcas.id"), nullable=False)

    marca = relationship("Marca")
from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Quilometragem(Base):
    __tablename__ = "quilometragens"

    id = Column(Integer, primary_key=True, index=True)

    veiculo_id = Column(
        Integer,
        ForeignKey("veiculos.id"),
        nullable=False
    )

    valor = Column(Integer, nullable=False)

    data_registro = Column(
        DateTime,
        default=datetime.now
    )

    veiculo = relationship("Veiculo")
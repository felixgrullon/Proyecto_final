from sqlalchemy import Column, Integer, String, DateTime,Double
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class PreciosCripto(Base):
    __tablename__ = 'precios_cripto'

    id = Column(Integer, primary_key=True)
    criptomoneda = Column(String(100), nullable=False)
    precio = Column(Double, nullable=False)
    fecha_de_carga = Column(DateTime, nullable=False)
    

    def __repr__(self):
        #return f"<Product(id={self.id}, name='{self.name}', description='{self.description}')>"
        #return f"<Product: id={self.id:3} | name={self.name:25} | description={self.description}>"
        #return f"<Historico(id={self.id}, p1='{self.p1}', p2='{self.p2}', points_p1='{self.points_p1}', points_p2='{self.points_p2}', datetime_game='{self.datetime_game}', result_game='{self.result_game}')>"
        return f"<id={self.id}, criptomoneda='{self.criptomoneda}', precio='{self.precio}', poifecha_de_carga='{self.fecha_de_carga}'>"
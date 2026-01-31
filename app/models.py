from sqlalchemy import Column,Integer,String,Float,Text
from database import Base


class ProductModel(Base):

    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)
    barcode = Column(Integer, unique=True, nullable=True)
    name = Column(String)
    description = Column(Text)
    price = Column(Float)
    quantity = Column(Integer)

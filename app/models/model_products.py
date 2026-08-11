from sqlalchemy import Column, Integer, String 
from app.db.base_class import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False, default=0)
    description = Column(String, nullable=False)
    stoct = Column(Integer, nullable=False, default=0)
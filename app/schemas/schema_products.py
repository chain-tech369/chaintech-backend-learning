from pydantic import BaseModel, ConfigDict
from typing import Optional




class ProductBase(BaseModel):
    name : str
    price : int
    description : str
    stoct : int

class ProductCreate(ProductBase):
    pass 

class ProductUpdate(BaseModel):
    name : Optional[str] = None
    price : Optional[int] = None
    description : Optional[str] = None
    stoct : Optional[int] = None

class ProductResponse(ProductBase):
    id : int

    model_config = ConfigDict(from_attributes=True)

class Product_Message_Response(BaseModel):
    message : str
    product: ProductResponse
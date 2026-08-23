from fastapi import APIRouter, Depends
from app.services.service_products import ProductService
from app.schemas.schema_products import (
    ProductResponse,
    Product_Message_Response,
    ProductCreate,
    ProductUpdate,
)
from sqlalchemy.orm import Session
from app.dependencies.dep_db import get_db
from typing import List
from app.messeges.messages import Product_Message

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=Product_Message_Response)
def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    service = ProductService(db)
    product = service.create_product(product_in)

    return {"message": Product_Message.CREATED, "product": product}


@router.get("/", response_model=List[ProductResponse])
def get_all(db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_all()


@router.get("/{product_id}", response_model=ProductResponse)
def get_by_id(product_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    product = service.get_by_id(product_id)

    if product is None:
        raise Product_Message.raise_not_found()

    return product


@router.put("/{product_id}", response_model=Product_Message_Response)
def update(product_id: int, product_in: ProductUpdate, db: Session = Depends(get_db)):
    service = ProductService(db)
    product = service.update_product(product_id, product_in)

    if product is None:
        raise Product_Message.raise_not_found()

    return {"message": Product_Message.UPDATED, "product": product}


@router.delete("/{product_id}", response_model=Product_Message_Response)
def delete(product_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    product = service.delete(product_id)

    if product is None:
        raise Product_Message.raise_not_found()

    return {"message": Product_Message.DELETED, "product": product}

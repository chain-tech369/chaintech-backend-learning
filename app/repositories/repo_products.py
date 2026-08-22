from app.models.model_products import Product
from sqlalchemy.orm import Session
from app.schemas.schema_products import ProductCreate, ProductUpdate
from app.core.logger import logger
from typing import List


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_product(self, product_in: ProductCreate) -> Product:

        try:

            product = Product(**product_in.model_dump())

            self.db.add(product)
            self.db.commit()
            self.db.refresh(product)

            return product

        except Exception:
            self.db.rollback()
            logger.exception("Error occurred while creating product")
            raise

    def get_all(self) -> List[Product]:
        try:

            logger.info("Retrieving all products")
            Products = self.db.query(Product).all()

            logger.info(f"Retrieved {len(Products)} product(s)")
            return Products

        except Exception:
            logger.exception("Database error while retrieving all products")
            raise

    def get_by_id(self, product_id: int):
        try:
            logger.info(f"Searching for product ID={product_id}")
            product = self.db.query(Product).filter(Product.id == product_id).first()

            if product:
                logger.info(f"Product found. ID={product_id}")
            else:
                logger.warning(f"Product not found. ID={product_id}")

            return product
        except Exception:

            logger.exception(f"Database error while retrieving product ID={product_id}")
            raise

    def update_product(self, product_id: int, product_in: ProductUpdate) -> Product:
        try:

            logger.info(f"Updating product ID={product_id}")
            product = self.get_by_id(product_id)

            if product is None:
                logger.warning(f"Cannot update. Product ID={product_id} not found")
                return None

            update_product = product_in.model_dump(exclude_unset=True)

            for field, value in update_product.items():
                setattr(product, field, value)

            logger.info("Committing update transaction")
            self.db.commit()

            logger.info("Refreshing updated product")
            self.db.refresh(product)

            logger.info(f"Product updated successfully. ID={product.id}")
            return product

        except Exception:
            self.db.rollback()
            logger.exception(f"Database error while updating product ID={product_id}")
            raise

    def delete(self, product_id: int):
        product = self.get_by_id(product_id)

        if product is None:
            return None

        self.db.delete(product)
        self.db.commit()

        return product

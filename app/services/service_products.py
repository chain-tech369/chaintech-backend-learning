from app.repositories.repo_products import ProductRepository
from sqlalchemy.orm import Session
from app.schemas.schema_products import ProductCreate, ProductUpdate





class ProductService:
    def __init__(self, db:Session):
        self.repo = ProductRepository(db)

    def create_product(self, product_in:ProductCreate):
        return self.repo.create_product(product_in)    

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, product_id:int):
        return self.repo.get_by_id(product_id)

    def update_product(self, product_id:int, product_in:ProductUpdate):
        return self.repo.update_product(product_id, product_in)

    def delete(self, product_id:int):
        return self.repo.delete(product_id)
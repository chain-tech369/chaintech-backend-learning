from app.repositories.repo_products import ProductRepository
from app.schemas.schema_products import ProductCreate
import pytest

@pytest.fixture
def repo_products(db):
    return ProductRepository(db)



@pytest.fixture
def product_data(repo_products):
    return repo_products.create_product(ProductCreate(
        name="Laptop",
        price=100,
        description="This is a test product",
        stoct=5
    ))
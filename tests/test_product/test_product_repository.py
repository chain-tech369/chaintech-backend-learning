from app.schemas.schema_products import  ProductUpdate


def test_create_product(product_data):
    
    assert product_data.name == "Laptop"
    assert product_data.price == 100
    assert product_data.description == "This is a test product"
    assert product_data.stoct == 5

def test_get_all_products(repo_products, product_data):
    products = repo_products.get_all()

    assert len(products) == 1
    assert products[0].name == "Laptop"
    assert products[0].price == 100
    assert products[0].description == "This is a test product"
    assert products[0].stoct == 5

def test_get_product_by_id(repo_products, product_data):
    product_id = product_data.id
    retrieved_product = repo_products.get_by_id(product_id)

    assert retrieved_product is not None
    assert retrieved_product.id == product_id
    assert retrieved_product.name == "Laptop"
    assert retrieved_product.price == 100
    assert retrieved_product.description == "This is a test product"
    assert retrieved_product.stoct == 5


def test_update_product(repo_products, product_data):
    product_id = product_data.id

    # Update product
    updated_product = ProductUpdate(
        name="Updated Laptop",
        price=120,
        description="Updated description",
        stoct=10
    )

    updated_product_data = repo_products.update_product(product_id, updated_product)

    assert updated_product_data.name == "Updated Laptop"
    assert updated_product_data.price == 120
    assert updated_product_data.description == "Updated description"
    assert updated_product_data.stoct == 10

def test_delete_product(repo_products, product_data):
    product_id = product_data.id

    # Delete product
    deleted_product = repo_products.delete(product_id)

    assert deleted_product is not None
    assert deleted_product.id == product_id

    # Verify that the product is no longer in the database
    retrieved_product = repo_products.get_by_id(product_id)
    assert retrieved_product is None

def test_get_product_not_found(repo_products):
    product_id = 999999  # Non-existent product ID
    retrieved_product = repo_products.get_by_id(product_id)

    assert retrieved_product is None

def test_update_product_not_found(repo_products):
    product_id = 999999  # Non-existent product ID
    updated_product = ProductUpdate(
        name="Non-existent Laptop",
        price=150,
        description="This product does not exist",
        stoct=0
    )

    updated_product_data = repo_products.update_product(product_id, updated_product)

    assert updated_product_data is None

def test_delete_product_not_found(repo_products):
    product_id = 999999  # Non-existent product ID
    deleted_product = repo_products.delete(product_id)

    assert deleted_product is None
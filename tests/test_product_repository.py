from app.repositories.repo_products import ProductRepository
from app.schemas.schema_products import ProductCreate, ProductUpdate


def test_create_product(db):
    repo = ProductRepository(db)

    product = ProductCreate(
        name="kuron",
        price=15000000,
        description="Gaming",
        stoct=1000
    )

    result = repo.create_product(product)

    assert result.id is not None
    assert result.name == "kuron"
    assert result.price == 15000000


def test_get_all_products(db):
    repo = ProductRepository(db)

    repo.create_product(
        ProductCreate(
            name="Phone",
            price=500,
            description="Android",
            stoct=20
        )
    )

    products = repo.get_all()

    assert len(products) == 1


def test_get_product_by_id(db):
    repo = ProductRepository(db)

    created = repo.create_product(
        ProductCreate(
            name="Keyboard",
            price=100,
            description="Mechanical",
            stoct=15
        )
    )

    product = repo.get_by_id(created.id)

    assert product is not None
    assert product.name == "Keyboard"

def test_get_product_not_found(db):
    repo = ProductRepository(db)

    product = repo.get_by_id(999)

    assert product is None


def test_update_product(db):
    repo = ProductRepository(db)

    created = repo.create_product(
        ProductCreate(
            name="Mouse",
            price=30,
            description="Wireless",
            stoct=8
        )
    )

    updated = repo.update_product(
        created.id,
        ProductUpdate(price=50)
    )

    assert updated.price == 50


def test_update_product_not_found(db):
    repo = ProductRepository(db)

    result = repo.update_product(
        999,
        ProductUpdate(price=100)
    )

    assert result is None


def test_delete_product(db):
    repo = ProductRepository(db)

    created = repo.create_product(
        ProductCreate(
            name="Monitor",
            price=250,
            description="27 inch",
            stoct=5
        )
    )

    repo.delete(created.id)

    product = repo.get_by_id(created.id)

    assert product is None

def test_delete_product_not_found(db):
    repo = ProductRepository(db)

    result = repo.delete(999)

    assert result is None
from unittest.mock import MagicMock

from app.services.service_products import ProductService
from app.schemas.schema_products import ProductCreate, ProductUpdate


def test_create_product():
    service = ProductService.__new__(ProductService)

    service.repo = MagicMock()

    product_in = ProductCreate(
        name="Laptop",
        price=1500,
        description="Gaming Laptop",
        stoct=10
    )

    expected_product = MagicMock()
    service.repo.create_product.return_value = expected_product

    result = service.create_product(product_in)

    service.repo.create_product.assert_called_once_with(product_in)
    assert result == expected_product


def test_get_all():
    service = ProductService.__new__(ProductService)

    service.repo = MagicMock()

    expected_products = [
        MagicMock(),
        MagicMock()
    ]

    service.repo.get_all.return_value = expected_products

    result = service.get_all()

    service.repo.get_all.assert_called_once()
    assert result == expected_products


def test_get_by_id():
    service = ProductService.__new__(ProductService)

    service.repo = MagicMock()

    expected_product = MagicMock()
    service.repo.get_by_id.return_value = expected_product

    result = service.get_by_id(1)

    service.repo.get_by_id.assert_called_once_with(1)
    assert result == expected_product


def test_update_product():
    service = ProductService.__new__(ProductService)

    service.repo = MagicMock()

    product_in = ProductUpdate(
        name="Updated Laptop",
        price=1800
    )

    expected_product = MagicMock()
    service.repo.update_product.return_value = expected_product

    result = service.update_product(1, product_in)

    service.repo.update_product.assert_called_once_with(1, product_in)
    assert result == expected_product


def test_delete_product():
    service = ProductService.__new__(ProductService)

    service.repo = MagicMock()

    expected_product = MagicMock()
    service.repo.delete.return_value = expected_product

    result = service.delete(1)

    service.repo.delete.assert_called_once_with(1)
    assert result == expected_product
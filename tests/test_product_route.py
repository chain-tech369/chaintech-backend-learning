

def test_create_product(client):

    response = client.post(
        "/products/",
        json={
            "name": "Laptop",
            "price": 1500,
            "description": "Gaming Laptop",
            "stoct": 10
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["product"]["name"] == "Laptop"
    assert data["product"]["price"] == 1500
    assert data["product"]["description"] == "Gaming Laptop"
    assert data["product"]["stoct"] == 10


def test_get_all_products(client):

    # Create a product first
    client.post(
        "/products/",
        json={
            "name": "Phone",
            "price": 500,
            "description": "Android Phone",
            "stoct": 20
        }
    )

    response = client.get("/products/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Phone"


def test_get_product_by_id(client):

    # Create product
    create_response = client.post(
        "/products/",
        json={
            "name": "Keyboard",
            "price": 100,
            "description": "Mechanical Keyboard",
            "stoct": 15
        }
    )

    assert create_response.status_code == 200

    product_id = create_response.json()["product"]["id"]

    # Get product
    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_id
    assert data["name"] == "Keyboard"
    assert data["price"] == 100


def test_get_product_not_found(client):

    response = client.get("/products/999999")

    assert response.status_code == 404


def test_update_product(client):

    # Create product
    create_response = client.post(
        "/products/",
        json={
            "name": "Mouse",
            "price": 30,
            "description": "Wireless Mouse",
            "stoct": 8
        }
    )

    assert create_response.status_code == 200

    product_id = create_response.json()["product"]["id"]

    # Update product
    response = client.put(
        f"/products/{product_id}",
        json={
            "name": "Updated Mouse",
            "price": 40
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["product"]["id"] == product_id
    assert data["product"]["name"] == "Updated Mouse"
    assert data["product"]["price"] == 40


def test_update_product_not_found(client):

    response = client.put(
        "/products/999999",
        json={
            "name": "Updated Product",
            "price": 100
        }
    )

    assert response.status_code == 404


def test_delete_product(client):

    # Create product
    create_response = client.post(
        "/products/",
        json={
            "name": "Monitor",
            "price": 250,
            "description": "27 inch Monitor",
            "stoct": 5
        }
    )

    assert create_response.status_code == 200

    product_id = create_response.json()["product"]["id"]

    # Delete product
    response = client.delete(
        f"/products/{product_id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["product"]["id"] == product_id


def test_delete_product_not_found(client):

    response = client.delete("/products/999999")

    assert response.status_code == 404
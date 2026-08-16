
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


def test_get_all_products(client, product_data):

    response = client.get("/products/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["id"] == product_data.id
    assert data[0]["name"] == product_data.name


def test_get_product_by_id(client, product_data):

    response = client.get(f"/products/{product_data.id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == product_data.id
    assert data["name"] == product_data.name
    assert data["price"] == product_data.price


def test_get_product_not_found(client):

    response = client.get("/products/999999")

    assert response.status_code == 404


def test_update_product(client, product_data):

    response = client.put(
        f"/products/{product_data.id}",
        json={
            "name": "Updated Phone",
            "price": 600
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["product"]["id"] == product_data.id
    assert data["product"]["name"] == "Updated Phone"
    assert data["product"]["price"] == 600


def test_update_product_not_found(client):

    response = client.put(
        "/products/999999",
        json={
            "name": "Updated Product",
            "price": 100
        }
    )

    assert response.status_code == 404


def test_delete_product(client, product_data):

    response = client.delete(
        f"/products/{product_data.id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["product"]["id"] == product_data.id


def test_delete_product_not_found(client):

    response = client.delete("/products/999999")

    assert response.status_code == 404
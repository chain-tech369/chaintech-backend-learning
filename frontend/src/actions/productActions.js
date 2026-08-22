import api from "../api/axios";

export async function createProduct(productData) {
  const response = await api.post("/products/", productData);

  return response.data;
}

export async function updateProduct(productId, productData) {
  const response = await api.put(
    `/products/${productId}`,
    productData
  );

  return response.data;
}

export async function deleteProduct(productId) {
  const response = await api.delete(`/products/${productId}`);

  return response.data;
}



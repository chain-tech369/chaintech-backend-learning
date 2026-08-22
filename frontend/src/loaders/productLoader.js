import api from "../api/axios";

export async function productsLoader() {
  const response = await api.get("/products/");

  return response.data;
}

export async function productLoader({ params }) {
  const response = await api.get(`/products/${params.productId}`);

  return response.data;
}
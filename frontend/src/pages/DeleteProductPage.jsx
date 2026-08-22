import { useLoaderData, useNavigate } from "react-router-dom";
import { useState } from "react";

import { deleteProduct } from "../actions/productActions";

import "../customcss/products.css";

export default function DeleteProductPage() {
  const product = useLoaderData();
  const navigate = useNavigate();

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handleDelete() {
    setLoading(true);
    setError(null);

    try {
      await deleteProduct(product.id);

      navigate("/products");
    } catch (error) {
      setError(
        error.response?.data?.detail ||
        "Failed to delete product"
      );

      setLoading(false);
    }
  }

  function handleCancel() {
    navigate(`/products/${product.id}`);
  }

  return (
    <div className="product-form-page">
      <div className="delete-product-card">

        <div className="delete-icon">
          !
        </div>

        <h1>Delete Product</h1>

        <p className="delete-warning">
          Are you sure you want to delete this product?
        </p>

        <div className="delete-product-info">
          <h2>{product.name}</h2>

          <p>
            Price: <strong>${product.price}</strong>
          </p>

          <p>
            Stock: <strong>{product.stock}</strong>
          </p>
        </div>

        {error && (
          <div className="product-error">
            {error}
          </div>
        )}

        <div className="delete-actions">

          <button
            type="button"
            className="cancel-btn"
            onClick={handleCancel}
            disabled={loading}
          >
            Cancel
          </button>

          <button
            type="button"
            className="delete-confirm-btn"
            onClick={handleDelete}
            disabled={loading}
          >
            {loading ? "Deleting..." : "Yes, Delete"}
          </button>

        </div>

      </div>
    </div>
  );
}
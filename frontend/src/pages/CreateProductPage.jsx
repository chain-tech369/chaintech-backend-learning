import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { createProduct } from "../actions/productActions";

import "../customcss/createproducts.css";

export default function CreateProductPage() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    name: "",
    price: "",
    description: "",
    stoct: "",
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  function handleChange(event) {
    const { name, value } = event.target;

    setForm((current) => ({
      ...current,
      [name]: value,
    }));
  }

  async function handleSubmit(event) {
    event.preventDefault();

    setLoading(true);
    setError(null);

    try {
      const response = await createProduct({
        name: form.name,
        price: Number(form.price),
        description: form.description,
        stoct: Number(form.stoct),
      });

      navigate(`/products/${response.product.id}`);
    } catch (error) {
      setError(
        error.response?.data?.detail ||
        "Failed to create product"
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="product-form-page">
      <div className="product-form-card">

        <div className="product-form-header">
          <h1>Create Product</h1>
          <p>Add a new product to your inventory.</p>
        </div>

        {error && (
          <div className="product-error">
            {error}
          </div>
        )}

        <form
          onSubmit={handleSubmit}
          className="product-form"
        >

          <div className="form-group">
            <label htmlFor="name">
              Product Name
            </label>

            <input
              id="name"
              name="name"
              type="text"
              placeholder="Enter product name"
              value={form.name}
              onChange={handleChange}
              required
            />
          </div>


          <div className="form-row">

            <div className="form-group">
              <label htmlFor="price">
                Price
              </label>

              <input
                id="price"
                name="price"
                type="number"
                step="0.01"
                min="0"
                placeholder="0.00"
                value={form.price}
                onChange={handleChange}
                required
              />
            </div>


            <div className="form-group">
              <label htmlFor="stoct">
                Stoct
              </label>

              <input
                id="stoct"
                name="stoct"
                type="number"
                min="0"
                placeholder="0"
                value={form.stoct}
                onChange={handleChange}
                required
              />
            </div>

          </div>


          <div className="form-group">
            <label htmlFor="description">
              Description
            </label>

            <textarea
              id="description"
              name="description"
              placeholder="Enter product description"
              value={form.description}
              onChange={handleChange}
              rows="5"
            />
          </div>


          <div className="product-form-actions">

            <button
              type="button"
              className="cancel-btn"
              onClick={() => navigate("/products")}
              disabled={loading}
            >
              Cancel
            </button>

            <button
              type="submit"
              className="update-btn"
              disabled={loading}
            >
              {loading
                ? "Creating..."
                : "Create Product"}
            </button>

          </div>

        </form>

      </div>
    </div>
  );
}
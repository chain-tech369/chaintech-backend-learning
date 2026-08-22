import {
  useLoaderData,
  useNavigate,
} from "react-router-dom";

import { useState } from "react";

import {
  updateProduct,
} from "../actions/productActions";

import "../customcss/products.css";

export default function EditProductPage() {
  const product = useLoaderData();
  const navigate = useNavigate();

  const [form, setForm] = useState({
    name: product.name,
    price: product.price,
    description: product.description,
    stoct: product.stoct,
  });

  const [loading, setLoading] = useState(false);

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

    try {
      const response = await updateProduct(
        product.id,
        {
          name: form.name,
          price: Number(form.price),
          description: form.description,
          stoct: Number(form.stoct),
        }
      );

      navigate(`/products/${response.product.id}`);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="product-form-page">
      <div className="product-form-card">

        <div className="product-form-header">
          <h1>Edit Product</h1>
          <p>Update the information for this product.</p>
        </div>

        <form onSubmit={handleSubmit} className="product-form">

          <div className="form-group">
            <label htmlFor="name">
              Product Name
            </label>

            <input
              id="name"
              name="name"
              type="text"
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
              value={form.description}
              onChange={handleChange}
              rows="5"
            />
          </div>

          <div className="product-form-actions">

            <button
              type="button"
              className="cancel-btn"
              onClick={() =>
                navigate(`/products/${product.id}`)
              }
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
                ? "Updating..."
                : "Update Product"}
            </button>

          </div>

        </form>

      </div>
    </div>
  );
}
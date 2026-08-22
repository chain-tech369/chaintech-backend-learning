import { Link, useLoaderData } from "react-router-dom";
import "../customcss/products.css";

export default function ProductsPage() {
  const products = useLoaderData();

  return (
    <div className="products-page">
      <div className="products-container">

        {/* Header */}
        <div className="products-header">
          <div>
            <h1>Products</h1>
            <p>Manage your products and inventory</p>
          </div>

          <Link to="/products/new" className="create-product-btn">
            + Create Product
          </Link>
        </div>

        {/* Products */}
        {products.length === 0 ? (
          <div className="empty-products">
            <h2>No products found</h2>
            <p>Start by creating your first product.</p>

            <Link to="/products/new" className="create-product-btn">
              Create Product
            </Link>
          </div>
        ) : (
          <div className="products-grid">
            {products.map((product) => (
              <div className="product-card" key={product.id}>

                <div className="product-card-content">
                  <span className="product-id">
                    Product #{product.id}
                  </span>

                  <h2>{product.name}</h2>

                  <p className="product-price">
                    ${product.price}
                  </p>
                </div>

                <div className="product-actions">
                  <Link
                    to={`/products/${product.id}`}
                    className="view-btn"
                  >
                    View
                  </Link>

                  <Link
                    to={`/products/${product.id}/edit`}
                    className="edit-btn"
                  >
                    Edit
                  </Link>
                </div>

              </div>
            ))}
          </div>
        )}

      </div>
    </div>
  );
}
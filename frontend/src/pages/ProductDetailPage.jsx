import {
  Link,
  useLoaderData,
} from "react-router-dom";

export default function ProductDetailPage() {
  const product = useLoaderData();

  return (
    <div>
      <h1>{product.name}</h1>

      <p>Price: ${product.price}</p>

      <p>
        Description: {product.description}
      </p>

      <p>
        Stoct: {product.stoct}
      </p>

      <Link to={`/products/${product.id}/edit`}>
        Edit Product
      </Link>
    </div>
  );
}
import { Link, Outlet } from "react-router-dom";

export default function MainLayout() {
  return (
    <div>
      <nav>
        <Link to="/">Home</Link>{" "}
        <Link to="/products">Products</Link>{" "}
        <Link to="/products/new">Create Product</Link>
      </nav>

      <hr />

      <main>
        <Outlet />
      </main>
    </div>
  );
}
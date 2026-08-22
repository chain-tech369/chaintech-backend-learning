import {
  createBrowserRouter,
} from "react-router-dom";

import MainLayout from "../layouts/MainLayout";

import HomePage from "../pages/HomePage";
import ProductsPage from "../pages/ProductsPage";
import ProductDetailPage from "../pages/ProductDetailPage";
import CreateProductPage from "../pages/CreateProductPage";
import EditProductPage from "../pages/EditProductPage";
import DeleteProductPage from "../pages/DeleteProductPage";

import {
  productsLoader,
  productLoader,
} from "../loaders/productLoader";

const router = createBrowserRouter([
  {
    path: "/",
    element: <MainLayout />,

    children: [
      {
        index: true,
        element: <HomePage />,
      },

      {
        path: "products",
        element: <ProductsPage />,
        loader: productsLoader,
      },

      {
        path: "products/new",
        element: <CreateProductPage />,
      },

      {
        path: "products/:productId",
        element: <ProductDetailPage />,
        loader: productLoader,
      },

      {
        path: "products/:productId/edit",
        element: <EditProductPage />,
        loader: productLoader,
      },

      {
  path: "/products/:id/delete",
  element: <DeleteProductPage />,
  loader: productLoader,
},
    ],
  },
]);

export default router;
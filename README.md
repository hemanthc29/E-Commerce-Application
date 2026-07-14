# Full Stack E-Commerce Application (NexusMart)

A complete, feature-rich Full Stack E-Commerce web application featuring a modern HTML5/CSS3/JavaScript frontend and a Django REST API backend using Function-Based Views (FBV) and SQLite database storage.

---

## 📁 Expected Project Folder Structure

```
ECommerceApplication/
│── Backend/
│     db.py
│     models.py
│     views.py
│     urls.py
│     manage.py
│     test_apis.py
│     ecommerce_backend/
│         __init__.py
│         settings.py
│         urls.py
│         wsgi.py
│
└── Frontend/
      index.html
      login.html
      register.html
      products.html
      cart.html
      checkout.html
      orders.html
      dashboard.html
      style.css
      script.js
```

---

## 🛠️ Technology Stack

- **Frontend**: HTML5, Vanilla CSS3 (Custom Glassmorphism Design System, CSS Variables, Responsive Grids), JavaScript (ES6), Fetch API.
- **Backend**: Django 5.0+, Function-Based Views (FBV), Django REST Framework / JSONResponses, `django-cors-headers`.
- **Database**: SQLite (`db.sqlite3`).

---

## 🌐 20 Function-Based REST API Endpoints

### 1. Customer Management Module
- `POST /customers/add/` - Register customer account.
- `GET /customers/` - Retrieve all customer accounts.
- `PUT /customers/update/<id>/` - Update customer address/details.
- `DELETE /customers/delete/<id>/` - Delete customer account.

### 2. Category Management Module
- `POST /categories/add/` - Create a product category.
- `GET /categories/` - List product categories.
- `PUT /categories/update/<id>/` - Update category details.
- `DELETE /categories/delete/<id>/` - Remove category.

### 3. Product Management Module
- `POST /products/add/` - Add new product into inventory.
- `GET /products/` - List all products in catalog.
- `PUT /products/update/<id>/` - Update product price, stock or details.
- `DELETE /products/delete/<id>/` - Remove product from store.

### 4. Shopping Cart Management Module
- `POST /cart/add/` - Add product to customer shopping cart.
- `GET /cart/` - Fetch all items in cart.
- `PUT /cart/update/<id>/` - Modify item quantity or subtotal.
- `DELETE /cart/delete/<id>/` - Remove item from cart.

### 5. Order Management Module
- `POST /orders/add/` - Place new customer order.
- `GET /orders/` - View all orders.
- `PUT /orders/update/<id>/` - Update payment & delivery status.
- `DELETE /orders/delete/<id>/` - Cancel/delete order.

---

## 🌟 Bonus Features Included

1. **Product Search & Category Filter**: Live keyword search and category/price sorting.
2. **Wishlist Management**: Heart toggle button to save items to personal wishlist.
3. **Product Ratings & Reviews**: Visual 5-star rating presentation.
4. **Order Tracking Timeline**: Interactive 5-step delivery tracking progress (`Processing` ➔ `Packed` ➔ `Shipped` ➔ `Out for Delivery` ➔ `Delivered`).
5. **Responsive Mobile Design**: Fluid grid layouts, dark/light theme switcher, animated notifications.

---

## 🚀 How to Run locally

### 1. Start Django Backend Server
```bash
python Backend/manage.py runserver 8000
```
*Database automatically initializes and populates sample seed testing data (Customer: Rahul Sharma, Category: Electronics, Product: Samsung Galaxy S25 Ultra, Cart Item 401, Order 501).*

### 2. Launch Frontend
Open `Frontend/index.html` in any web browser, or serve with standard static server.

### 3. Automated API Verification
Run unit and integration tests for all 20 APIs:
```bash
python Backend/test_apis.py
```

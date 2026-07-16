# 🛍️ NexusMart - Full Stack E-Commerce Web Application

[![Django](https://img.shields.io/badge/Backend-Django%205.0-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![JavaScript](https://img.shields.io/badge/Frontend-ES6%2B%20HTML5%2FCSS3-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/)
[![Database](https://img.shields.io/badge/Database-SQLite3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Architecture](https://img.shields.io/badge/Architecture-REST%20APIs%20(FBV)-FF6F61?style=for-the-badge)](https://www.django-rest-framework.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

---

## 📌 Project Overview

**NexusMart** is a state-of-the-art, feature-complete **Full Stack E-Commerce Web Application** designed with a modern **Glassmorphism UI** aesthetic and powered by a high-performance **Django REST API Backend**. 

Built with seamless responsiveness, real-time client-side interactivity, and full CRUD capability across 5 fundamental business modules (Customers, Categories, Products, Cart, and Orders), NexusMart provides an end-to-end shopping experience—from product discovery to interactive 5-stage order tracking.

---

## 🖼️ Application Screenshots & Visual Showcase

### 🏠 1. Home & Landing Page (`index.html`)
> Modern glassmorphic hero banner, top navigation bar with cart item counter badge, featured categories, trending products, and star rating highlights.
![NexusMart Home Page](screenshots/home_page.png)

---

### 📦 2. Product Catalog & Live Filters (`products.html`)
> Catalog view with real-time keyword search bar, category filters, price sorting, rating filters, stock status badges, and dynamic cart/wishlist integration.
![NexusMart Product Catalog](screenshots/products_page.png)

---

### 🛒 3. Shopping Cart View (`cart.html`)
> Cart overview with real-time quantity modifiers, item price calculations, subtotal breakdown, discount coupon inputs, and direct checkout redirect.
![NexusMart Shopping Cart](screenshots/cart_page.png)

---

### 💳 4. Secure Checkout Portal (`checkout.html`)
> Multi-step checkout form capturing customer shipping addresses, delivery details, and payment options (UPI, Credit Card, Net Banking, Cash on Delivery).
![NexusMart Checkout Portal](screenshots/checkout_page.png)

---

### 🚚 5. Order Tracking & 5-Step Progress Timeline (`orders.html`)
> Customer order history and visual 5-stage tracking status bar (`Processing` ➔ `Packed` ➔ `Shipped` ➔ `Out for Delivery` ➔ `Delivered`).
![NexusMart Order Tracking](screenshots/orders_page.png)

---

### 📊 6. Admin Store Management Dashboard (`dashboard.html`)
> Administrative control panel featuring revenue metrics, active orders, low inventory stock warnings, and instant catalog CRUD shortcuts.
![NexusMart Admin Dashboard](screenshots/dashboard_page.png)

---

### 🔐 7. Customer & Admin Authentication (`login.html`)
> Secure login and account registration interfaces with client-side form validation and session authentication.
![NexusMart Authentication](screenshots/login_page.png)

---

## 🏗️ Detailed Project Directory Structure

```
E-Commerce Application/
├── 📁 Backend/                         # Django REST API Backend
│   ├── 📄 db.sqlite3                   # Relational SQLite Database Storage
│   ├── 📄 manage.py                    # Django CLI Execution Utility
│   ├── 📄 models.py                    # Object Data Models (Customer, Category, Product, Cart, Order)
│   ├── 📄 views.py                     # 20 Function-Based REST API View Handlers
│   ├── 📄 urls.py                      # Django Modular Route Endpoint Mapping
│   ├── 📄 test_apis.py                 # Automated REST API Verification Test Suite
│   └── 📁 ecommerce_backend/           # Project Configuration Module
│       ├── 📄 settings.py             # App Settings, CORS, & App Declarations
│       ├── 📄 urls.py                 # Root URL Resolver
│       └── 📄 wsgi.py                 # Web Server Gateway Interface
│
├── 📁 Frontend/                        # Modern Client Web Interface
│   ├── 📄 index.html                  # Main Landing & Featured Showcases
│   ├── 📄 products.html               # Catalog, Filtering & Dynamic Grid
│   ├── 📄 cart.html                   # Cart Items, Quantities & Order Summary
│   ├── 📄 checkout.html               # Multi-Step Address & Payment Gateway UI
│   ├── 📄 orders.html                 # Customer History & 5-Step Progress Timeline
│   ├── 📄 dashboard.html              # Admin Store Control & Analytics Panel
│   ├── 📄 login.html                  # Secure Customer & Admin Authentication
│   ├── 📄 register.html               # Customer Registration Portal
│   ├── 📄 style.css                   # Custom Glassmorphism Styling & Design System
│   └── 📄 script.js                   # Dynamic REST API Consumer & State Management
│
├── 📁 screenshots/                     # Documentation & README Image Assets
│   ├── 🖼️ home_page.png               # Home Page Screenshot
│   ├── 🖼️ products_page.png           # Products Catalog Screenshot
│   ├── 🖼️ cart_page.png               # Cart Page Screenshot
│   ├── 🖼️ checkout_page.png           # Checkout Page Screenshot
│   ├── 🖼️ orders_page.png             # Order Tracking Screenshot
│   ├── 🖼️ dashboard_page.png          # Admin Dashboard Screenshot
│   └── 🖼️ login_page.png              # Auth & Login Screenshot
│
└── 📄 README.md                        # Comprehensive Project Documentation
```

---

## ✨ Key Features & Business Modules

### 👤 1. Customer Management Module
- **Registration & Authentication**: Signup and login with validation and session management.
- **Profile Management**: Update delivery address, phone, and contact details dynamically.

### 🏷️ 2. Category & Taxonomy System
- Categorize catalog across **Electronics, Fashion, Home Appliances, Gadgets**, and custom tags.
- Admin category creation and taxonomy updates.

### 🛍️ 3. Product Catalog & Inventory Engine
- Detailed product cards with pricing, stock counts, star ratings, and brand details.
- Real-time product search bar, instant category filters, and price sorting.
- Interactive Wishlist heart toggle to save favorite items locally.

### 🛒 4. Shopping Cart & Dynamic Checkout
- Real-time total calculation, unit quantity modifications, and item deletion.
- Coupon code system and payment method selector (UPI, Credit/Debit Cards, Net Banking, Cash on Delivery).

### 🚚 5. Order Tracking & Delivery Timeline
- **5-Stage Interactive Delivery Progress Bar**:
  `Processing` ➔ `Packed` ➔ `Shipped` ➔ `Out for Delivery` ➔ `Delivered`
- Full order history with real-time status tracking.

### 📊 6. Store Management Admin Dashboard
- Metrics overview: Revenue, Total Orders, Active Customers, Low Stock Alerts.
- Quick action shortcuts to edit catalog items, review pending orders, or modify category rules.

---

## 🛠️ Technology Stack & Architecture

| Layer | Technologies & Libraries |
| :--- | :--- |
| **Frontend** | HTML5, Vanilla CSS3 (CSS Variables, Responsive Flex/Grid, Glassmorphism, Modern Typography), JavaScript (ES6+), Fetch API |
| **Backend Framework** | Django 5.0+, Function-Based Views (FBV), `django-cors-headers` |
| **Data Protocol** | RESTful JSON APIs (`JsonResponse`) |
| **Database** | SQLite 3 (`db.sqlite3`) |
| **Testing** | Automated Python API Test Suite (`test_apis.py`) |

---

## 🔌 Complete REST API Endpoint Reference (20 APIs)

NexusMart provides **20 Function-Based REST API Endpoints** organized cleanly into 5 core modules:

### 1️⃣ Customer APIs
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/customers/add/` | Register a new customer account |
| `GET` | `/customers/` | Retrieve list of all registered customers |
| `PUT` | `/customers/update/<id>/` | Update customer address and profile details |
| `DELETE` | `/customers/delete/<id>/` | Remove a customer account |

### 2️⃣ Category APIs
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/categories/add/` | Create a new product category |
| `GET` | `/categories/` | List all product categories |
| `PUT` | `/categories/update/<id>/` | Modify category details |
| `DELETE` | `/categories/delete/<id>/` | Delete a category |

### 3️⃣ Product APIs
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/products/add/` | Add new item to store catalog |
| `GET` | `/products/` | Retrieve inventory catalog with filters |
| `PUT` | `/products/update/<id>/` | Update price, stock, or details |
| `DELETE` | `/products/delete/<id>/` | Delete product from catalog |

### 4️⃣ Shopping Cart APIs
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/cart/add/` | Add product to active cart |
| `GET` | `/cart/` | Fetch current customer shopping cart items |
| `PUT` | `/cart/update/<id>/` | Adjust cart item quantity or pricing |
| `DELETE` | `/cart/delete/<id>/` | Remove item from cart |

### 5️⃣ Order APIs
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/orders/add/` | Checkout and create new order |
| `GET` | `/orders/` | List all customer orders |
| `PUT` | `/orders/update/<id>/` | Update order delivery or payment status |
| `DELETE` | `/orders/delete/<id>/` | Cancel or delete an order |

---

## 💻 Key Source Code Snippets

### 🐍 Backend Data Model Schema (`Backend/models.py`)
```python
from django.db import models

class Product(models.Model):
    product_id = models.IntegerField(primary_key=True)
    product_name = models.CharField(max_length=255)
    category = models.CharField(max_length=255)
    brand = models.CharField(max_length=255)
    price = models.FloatField()
    stock = models.IntegerField(default=0)
    image_url = models.CharField(max_length=500, blank=True, default='')
    description = models.TextField(blank=True, default='')

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "product_name": self.product_name,
            "category": self.category,
            "brand": self.brand,
            "price": self.price,
            "stock": self.stock,
            "image_url": self.image_url,
            "description": self.description,
        }
```

### ⚡ Function-Based View (FBV) Sample (`Backend/views.py`)
```python
@csrf_exempt
def get_products(request):
    if request.method == 'GET':
        products = Product.objects.all()
        return JsonResponse([p.to_dict() for p in products], safe=False)
```

---

## 🚀 Quickstart & Setup Guide

### Prerequisites
- Python 3.10 or higher installed on system.
- Modern web browser (Chrome, Edge, Firefox, Safari).

### Step 1: Start Django REST API Backend
```bash
# Navigate to Backend folder
cd Backend

# Run Django Development Server on port 8000
python manage.py runserver 8000
```
> ℹ️ *The database automatically seeds default testing data on initial startup.*

### Step 2: Open Frontend Web Application
- Simply double click or open `Frontend/index.html` in your favorite browser.
- Alternatively, run a live static server:
```bash
# From project root
npx serve Frontend
```

### Step 3: Run Automated Backend API Tests
Execute the automated test script to verify all 20 REST endpoints:
```bash
python Backend/test_apis.py
```

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).

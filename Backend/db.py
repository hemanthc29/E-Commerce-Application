import os
import sys
import django

def init_db():
    """Setup Django standalone environment and seed initial sample data."""
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(backend_dir)
    if backend_dir not in sys.path:
        sys.path.insert(0, backend_dir)
    if root_dir not in sys.path:
        sys.path.insert(0, root_dir)

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_backend.settings')
    try:
        django.setup()
    except Exception as e:
        print("Django setup status:", e)

    from Backend.models import Customer, Category, Product, ShoppingCart, Order

    # Seed Sample Customer
    if not Customer.objects.filter(customer_id=101).exists():
        Customer.objects.create(
            customer_id=101,
            full_name="Rahul Sharma",
            email="rahul@gmail.com",
            phone="9876543210",
            address="Hyderabad",
            password="rahul123"
        )
        print("Seeded sample customer: Rahul Sharma")

    # Seed Categories
    categories_data = [
        {"category_id": 201, "category_name": "Electronics", "description": "Mobiles, Laptops, Accessories"},
        {"category_id": 202, "category_name": "Fashion", "description": "Men & Women Apparel, Shoes, Watches"},
        {"category_id": 203, "category_name": "Home & Living", "description": "Furniture, Decor, Kitchenware"},
        {"category_id": 204, "category_name": "Books & Gaming", "description": "Bestsellers, Consoles, Accessories"}
    ]
    for cat in categories_data:
        if not Category.objects.filter(category_id=cat["category_id"]).exists():
            Category.objects.create(**cat)
            print(f"Seeded category: {cat['category_name']}")

    # Seed Products
    products_data = [
        {
            "product_id": 301,
            "product_name": "Samsung Galaxy S25 Ultra",
            "category": "Electronics",
            "brand": "Samsung",
            "price": 79999.0,
            "stock": 50,
            "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?auto=format&fit=crop&w=600&q=80",
            "description": "Latest Samsung flagship smartphone with Dynamic AMOLED 2X display and AI features."
        },
        {
            "product_id": 302,
            "product_name": "Apple MacBook Pro M3",
            "category": "Electronics",
            "brand": "Apple",
            "price": 169900.0,
            "stock": 25,
            "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=600&q=80",
            "description": "Supercharged performance with M3 Pro chip, liquid retina display & long battery life."
        },
        {
            "product_id": 303,
            "product_name": "Sony WH-1000XM5 ANC Headphones",
            "category": "Electronics",
            "brand": "Sony",
            "price": 29990.0,
            "stock": 40,
            "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=600&q=80",
            "description": "Industry-leading noise canceling wireless headphones with premium spatial audio."
        },
        {
            "product_id": 304,
            "product_name": "Nike Air Max 270 Sneakers",
            "category": "Fashion",
            "brand": "Nike",
            "price": 12495.0,
            "stock": 60,
            "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=600&q=80",
            "description": "Bold aesthetics with high-grade cushioning technology for maximum comfort."
        },
        {
            "product_id": 305,
            "product_name": "Fossil Minimalist Analog Watch",
            "category": "Fashion",
            "brand": "Fossil",
            "price": 8995.0,
            "stock": 35,
            "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=600&q=80",
            "description": "Sleek stainless steel watch crafted for modern elegance and durability."
        },
        {
            "product_id": 306,
            "product_name": "Modern Ergonomic Desk Chair",
            "category": "Home & Living",
            "brand": "ErgoMax",
            "price": 14999.0,
            "stock": 15,
            "image_url": "https://images.unsplash.com/photo-1580481072645-022f9a6d127b?auto=format&fit=crop&w=600&q=80",
            "description": "Breathable mesh back with multi-level lumbar support and customizable armrests."
        }
    ]

    for p in products_data:
        if not Product.objects.filter(product_id=p["product_id"]).exists():
            Product.objects.create(**p)
            print(f"Seeded product: {p['product_name']}")

    # Seed Cart
    if not ShoppingCart.objects.filter(cart_id=401).exists():
        ShoppingCart.objects.create(
            cart_id=401,
            customer_name="Rahul Sharma",
            product_name="Samsung Galaxy S25 Ultra",
            quantity=1,
            price=79999.0,
            total_price=79999.0
        )
        print("Seeded sample cart item 401")

    # Seed Orders
    orders_data = [
        {
            "order_id": 501,
            "customer_name": "Rahul Sharma",
            "order_date": "2026-07-15",
            "total_amount": 79999.0,
            "payment_method": "UPI",
            "payment_status": "Paid",
            "delivery_status": "Processing"
        },
        {
            "order_id": 502,
            "customer_name": "Rahul Sharma",
            "order_date": "2026-07-10",
            "total_amount": 12495.0,
            "payment_method": "Credit Card",
            "payment_status": "Paid",
            "delivery_status": "Delivered"
        }
    ]
    for o in orders_data:
        if not Order.objects.filter(order_id=o["order_id"]).exists():
            Order.objects.create(**o)
            print(f"Seeded sample order {o['order_id']}")

if __name__ == "__main__":
    init_db()

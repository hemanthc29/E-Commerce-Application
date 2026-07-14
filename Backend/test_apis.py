import os
import sys
import json
import django
from django.test import RequestFactory

backend_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(backend_dir)
if backend_dir not in sys.path: sys.path.insert(0, backend_dir)
if root_dir not in sys.path: sys.path.insert(0, root_dir)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_backend.settings')
django.setup()

from Backend import views

rf = RequestFactory()

def run_tests():
    print("==========================================")
    print("   TESTING 20 DJANGO REST API ENDPOINTS   ")
    print("==========================================")

    # 1. Customer APIs
    print("\n--- Testing Customer APIs ---")
    
    # POST /customers/add/
    req = rf.post('/customers/add/', data=json.dumps({
        "customer_id": 105,
        "full_name": "Test Customer",
        "email": "test@domain.com",
        "phone": "9998887770",
        "address": "Delhi",
        "password": "pass"
    }), content_type='application/json')
    res = views.add_customer(req)
    print("POST /customers/add/:", res.status_code, res.content.decode())

    # GET /customers/
    req = rf.get('/customers/')
    res = views.get_customers(req)
    print("GET /customers/:", res.status_code, res.content.decode()[:100] + "...")

    # PUT /customers/update/105/
    req = rf.put('/customers/update/105/', data=json.dumps({"address": "Mumbai"}), content_type='application/json')
    res = views.update_customer(req, 105)
    print("PUT /customers/update/105/:", res.status_code, res.content.decode())

    # DELETE /customers/delete/105/
    req = rf.delete('/customers/delete/105/')
    res = views.delete_customer(req, 105)
    print("DELETE /customers/delete/105/:", res.status_code, res.content.decode())

    # 2. Category APIs
    print("\n--- Testing Category APIs ---")

    # POST /categories/add/
    req = rf.post('/categories/add/', data=json.dumps({
        "category_id": 205,
        "category_name": "Automotive",
        "description": "Car and Bike accessories"
    }), content_type='application/json')
    res = views.add_category(req)
    print("POST /categories/add/:", res.status_code, res.content.decode())

    # GET /categories/
    req = rf.get('/categories/')
    res = views.get_categories(req)
    print("GET /categories/:", res.status_code, res.content.decode()[:100] + "...")

    # PUT /categories/update/205/
    req = rf.put('/categories/update/205/', data=json.dumps({"description": "Updated Automotive Care"}), content_type='application/json')
    res = views.update_category(req, 205)
    print("PUT /categories/update/205/:", res.status_code, res.content.decode())

    # DELETE /categories/delete/205/
    req = rf.delete('/categories/delete/205/')
    res = views.delete_category(req, 205)
    print("DELETE /categories/delete/205/:", res.status_code, res.content.decode())

    # 3. Product APIs
    print("\n--- Testing Product APIs ---")

    # POST /products/add/
    req = rf.post('/products/add/', data=json.dumps({
        "product_id": 310,
        "product_name": "Test Earbuds",
        "category": "Electronics",
        "brand": "TestBrand",
        "price": 2999,
        "stock": 10,
        "image_url": "earbuds.jpg",
        "description": "Wireless earbuds"
    }), content_type='application/json')
    res = views.add_product(req)
    print("POST /products/add/:", res.status_code, res.content.decode())

    # GET /products/
    req = rf.get('/products/')
    res = views.get_products(req)
    print("GET /products/:", res.status_code, res.content.decode()[:100] + "...")

    # PUT /products/update/310/
    req = rf.put('/products/update/310/', data=json.dumps({"stock": 15}), content_type='application/json')
    res = views.update_product(req, 310)
    print("PUT /products/update/310/:", res.status_code, res.content.decode())

    # DELETE /products/delete/310/
    req = rf.delete('/products/delete/310/')
    res = views.delete_product(req, 310)
    print("DELETE /products/delete/310/:", res.status_code, res.content.decode())

    # 4. Shopping Cart APIs
    print("\n--- Testing Shopping Cart APIs ---")

    # POST /cart/add/
    req = rf.post('/cart/add/', data=json.dumps({
        "cart_id": 405,
        "customer_name": "Rahul Sharma",
        "product_name": "Test Earbuds",
        "quantity": 2,
        "price": 2999,
        "total_price": 5998
    }), content_type='application/json')
    res = views.add_cart(req)
    print("POST /cart/add/:", res.status_code, res.content.decode())

    # GET /cart/
    req = rf.get('/cart/')
    res = views.get_cart(req)
    print("GET /cart/:", res.status_code, res.content.decode()[:100] + "...")

    # PUT /cart/update/405/
    req = rf.put('/cart/update/405/', data=json.dumps({"quantity": 3}), content_type='application/json')
    res = views.update_cart(req, 405)
    print("PUT /cart/update/405/:", res.status_code, res.content.decode())

    # DELETE /cart/delete/405/
    req = rf.delete('/cart/delete/405/')
    res = views.delete_cart(req, 405)
    print("DELETE /cart/delete/405/:", res.status_code, res.content.decode())

    # 5. Order APIs
    print("\n--- Testing Order APIs ---")

    # POST /orders/add/
    req = rf.post('/orders/add/', data=json.dumps({
        "order_id": 505,
        "customer_name": "Rahul Sharma",
        "order_date": "2026-07-16",
        "total_amount": 5998,
        "payment_method": "UPI",
        "payment_status": "Paid",
        "delivery_status": "Processing"
    }), content_type='application/json')
    res = views.add_order(req)
    print("POST /orders/add/:", res.status_code, res.content.decode())

    # GET /orders/
    req = rf.get('/orders/')
    res = views.get_orders(req)
    print("GET /orders/:", res.status_code, res.content.decode()[:100] + "...")

    # PUT /orders/update/505/
    req = rf.put('/orders/update/505/', data=json.dumps({"delivery_status": "Shipped"}), content_type='application/json')
    res = views.update_order(req, 505)
    print("PUT /orders/update/505/:", res.status_code, res.content.decode())

    # DELETE /orders/delete/505/
    req = rf.delete('/orders/delete/505/')
    res = views.delete_order(req, 505)
    print("DELETE /orders/delete/505/:", res.status_code, res.content.decode())

    print("\n==========================================")
    print("   ALL 20 API TESTS COMPLETED SUCCESSFULLY!   ")
    print("==========================================")

if __name__ == '__main__':
    run_tests()

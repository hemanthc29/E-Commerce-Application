import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Customer, Category, Product, ShoppingCart, Order

# Helper for parsing request body
def parse_body(request):
    try:
        return json.loads(request.body.decode('utf-8'))
    except Exception:
        return {}

# ==========================================
# 1. CUSTOMER MANAGEMENT APIS (FBV)
# ==========================================

@csrf_exempt
def add_customer(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    data = parse_body(request)
    try:
        # Generate ID if not provided
        cid = data.get('customer_id')
        if not cid:
            last = Customer.objects.order_by('-customer_id').first()
            cid = (last.customer_id + 1) if last else 101

        customer = Customer.objects.create(
            customer_id=cid,
            full_name=data.get('full_name', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            address=data.get('address', ''),
            password=data.get('password', '')
        )
        return JsonResponse({'message': 'Customer registered successfully', 'customer': customer.to_dict()}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def get_customers(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    customers = Customer.objects.all()
    return JsonResponse([c.to_dict() for c in customers], safe=False, status=200)

@csrf_exempt
def update_customer(request, id):
    if request.method not in ['PUT', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        customer = Customer.objects.get(customer_id=id)
        data = parse_body(request)
        if 'full_name' in data: customer.full_name = data['full_name']
        if 'email' in data: customer.email = data['email']
        if 'phone' in data: customer.phone = data['phone']
        if 'address' in data: customer.address = data['address']
        if 'password' in data: customer.password = data['password']
        customer.save()
        return JsonResponse({'message': 'Customer updated successfully', 'customer': customer.to_dict()}, status=200)
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Customer not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def delete_customer(request, id):
    if request.method not in ['DELETE', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        customer = Customer.objects.get(customer_id=id)
        customer.delete()
        return JsonResponse({'message': 'Customer deleted successfully'}, status=200)
    except Customer.DoesNotExist:
        return JsonResponse({'error': 'Customer not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# ==========================================
# 2. CATEGORY MANAGEMENT APIS (FBV)
# ==========================================

@csrf_exempt
def add_category(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    data = parse_body(request)
    try:
        cat_id = data.get('category_id')
        if not cat_id:
            last = Category.objects.order_by('-category_id').first()
            cat_id = (last.category_id + 1) if last else 201

        category = Category.objects.create(
            category_id=cat_id,
            category_name=data.get('category_name', ''),
            description=data.get('description', '')
        )
        return JsonResponse({'message': 'Category added successfully', 'category': category.to_dict()}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def get_categories(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    categories = Category.objects.all()
    return JsonResponse([cat.to_dict() for cat in categories], safe=False, status=200)

@csrf_exempt
def update_category(request, id):
    if request.method not in ['PUT', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        category = Category.objects.get(category_id=id)
        data = parse_body(request)
        if 'category_name' in data: category.category_name = data['category_name']
        if 'description' in data: category.description = data['description']
        category.save()
        return JsonResponse({'message': 'Category updated successfully', 'category': category.to_dict()}, status=200)
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def delete_category(request, id):
    if request.method not in ['DELETE', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        category = Category.objects.get(category_id=id)
        category.delete()
        return JsonResponse({'message': 'Category deleted successfully'}, status=200)
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Category not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# ==========================================
# 3. PRODUCT MANAGEMENT APIS (FBV)
# ==========================================

@csrf_exempt
def add_product(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    data = parse_body(request)
    try:
        pid = data.get('product_id')
        if not pid:
            last = Product.objects.order_by('-product_id').first()
            pid = (last.product_id + 1) if last else 301

        product = Product.objects.create(
            product_id=pid,
            product_name=data.get('product_name', ''),
            category=data.get('category', ''),
            brand=data.get('brand', ''),
            price=float(data.get('price', 0)),
            stock=int(data.get('stock', 0)),
            image_url=data.get('image_url', ''),
            description=data.get('description', '')
        )
        return JsonResponse({'message': 'Product added successfully', 'product': product.to_dict()}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def get_products(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    products = Product.objects.all()
    return JsonResponse([p.to_dict() for p in products], safe=False, status=200)

@csrf_exempt
def update_product(request, id):
    if request.method not in ['PUT', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        product = Product.objects.get(product_id=id)
        data = parse_body(request)
        if 'product_name' in data: product.product_name = data['product_name']
        if 'category' in data: product.category = data['category']
        if 'brand' in data: product.brand = data['brand']
        if 'price' in data: product.price = float(data['price'])
        if 'stock' in data: product.stock = int(data['stock'])
        if 'image_url' in data: product.image_url = data['image_url']
        if 'description' in data: product.description = data['description']
        product.save()
        return JsonResponse({'message': 'Product updated successfully', 'product': product.to_dict()}, status=200)
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def delete_product(request, id):
    if request.method not in ['DELETE', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        product = Product.objects.get(product_id=id)
        product.delete()
        return JsonResponse({'message': 'Product deleted successfully'}, status=200)
    except Product.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# ==========================================
# 4. SHOPPING CART MANAGEMENT APIS (FBV)
# ==========================================

@csrf_exempt
def add_cart(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    data = parse_body(request)
    try:
        cid = data.get('cart_id')
        if not cid:
            last = ShoppingCart.objects.order_by('-cart_id').first()
            cid = (last.cart_id + 1) if last else 401

        qty = int(data.get('quantity', 1))
        price = float(data.get('price', 0))
        tot_price = data.get('total_price', qty * price)

        cart_item = ShoppingCart.objects.create(
            cart_id=cid,
            customer_name=data.get('customer_name', 'Guest'),
            product_name=data.get('product_name', ''),
            quantity=qty,
            price=price,
            total_price=float(tot_price)
        )
        return JsonResponse({'message': 'Item added to cart', 'cart_item': cart_item.to_dict()}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def get_cart(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    cart_items = ShoppingCart.objects.all()
    return JsonResponse([item.to_dict() for item in cart_items], safe=False, status=200)

@csrf_exempt
def update_cart(request, id):
    if request.method not in ['PUT', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        item = ShoppingCart.objects.get(cart_id=id)
        data = parse_body(request)
        if 'quantity' in data:
            item.quantity = int(data['quantity'])
            item.total_price = item.quantity * item.price
        if 'customer_name' in data: item.customer_name = data['customer_name']
        if 'product_name' in data: item.product_name = data['product_name']
        if 'price' in data:
            item.price = float(data['price'])
            item.total_price = item.quantity * item.price
        if 'total_price' in data: item.total_price = float(data['total_price'])
        item.save()
        return JsonResponse({'message': 'Cart item updated', 'cart_item': item.to_dict()}, status=200)
    except ShoppingCart.DoesNotExist:
        return JsonResponse({'error': 'Cart item not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def delete_cart(request, id):
    if request.method not in ['DELETE', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        item = ShoppingCart.objects.get(cart_id=id)
        item.delete()
        return JsonResponse({'message': 'Item removed from cart'}, status=200)
    except ShoppingCart.DoesNotExist:
        return JsonResponse({'error': 'Cart item not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


# ==========================================
# 5. ORDER MANAGEMENT APIS (FBV)
# ==========================================

@csrf_exempt
def add_order(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    data = parse_body(request)
    try:
        oid = data.get('order_id')
        if not oid:
            last = Order.objects.order_by('-order_id').first()
            oid = (last.order_id + 1) if last else 501

        order = Order.objects.create(
            order_id=oid,
            customer_name=data.get('customer_name', ''),
            order_date=data.get('order_date', '2026-07-15'),
            total_amount=float(data.get('total_amount', 0)),
            payment_method=data.get('payment_method', 'UPI'),
            payment_status=data.get('payment_status', 'Paid'),
            delivery_status=data.get('delivery_status', 'Processing')
        )
        return JsonResponse({'message': 'Order placed successfully', 'order': order.to_dict()}, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def get_orders(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    orders = Order.objects.all()
    return JsonResponse([o.to_dict() for o in orders], safe=False, status=200)

@csrf_exempt
def update_order(request, id):
    if request.method not in ['PUT', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        order = Order.objects.get(order_id=id)
        data = parse_body(request)
        if 'customer_name' in data: order.customer_name = data['customer_name']
        if 'order_date' in data: order.order_date = data['order_date']
        if 'total_amount' in data: order.total_amount = float(data['total_amount'])
        if 'payment_method' in data: order.payment_method = data['payment_method']
        if 'payment_status' in data: order.payment_status = data['payment_status']
        if 'delivery_status' in data: order.delivery_status = data['delivery_status']
        order.save()
        return JsonResponse({'message': 'Order updated successfully', 'order': order.to_dict()}, status=200)
    except Order.DoesNotExist:
        return JsonResponse({'error': 'Order not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def delete_order(request, id):
    if request.method not in ['DELETE', 'POST']:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    try:
        order = Order.objects.get(order_id=id)
        order.delete()
        return JsonResponse({'message': 'Order cancelled / deleted successfully'}, status=200)
    except Order.DoesNotExist:
        return JsonResponse({'error': 'Order not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

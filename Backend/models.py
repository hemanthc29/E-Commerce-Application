from django.db import models

class Customer(models.Model):
    class Meta:
        app_label = 'Backend'

    customer_id = models.IntegerField(primary_key=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    password = models.CharField(max_length=255)

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "full_name": self.full_name,
            "email": self.email,
            "phone": self.phone,
            "address": self.address,
            "password": self.password,
        }

class Category(models.Model):
    class Meta:
        app_label = 'Backend'

    category_id = models.IntegerField(primary_key=True)
    category_name = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')

    def to_dict(self):
        return {
            "category_id": self.category_id,
            "category_name": self.category_name,
            "description": self.description,
        }

class Product(models.Model):
    class Meta:
        app_label = 'Backend'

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

class ShoppingCart(models.Model):
    class Meta:
        app_label = 'Backend'

    cart_id = models.IntegerField(primary_key=True)
    customer_name = models.CharField(max_length=255)
    product_name = models.CharField(max_length=255)
    quantity = models.IntegerField(default=1)
    price = models.FloatField()
    total_price = models.FloatField()

    def to_dict(self):
        return {
            "cart_id": self.cart_id,
            "customer_name": self.customer_name,
            "product_name": self.product_name,
            "quantity": self.quantity,
            "price": self.price,
            "total_price": self.total_price,
        }

class Order(models.Model):
    class Meta:
        app_label = 'Backend'

    order_id = models.IntegerField(primary_key=True)
    customer_name = models.CharField(max_length=255)
    order_date = models.CharField(max_length=50) # e.g. "2026-07-15"
    total_amount = models.FloatField()
    payment_method = models.CharField(max_length=100) # UPI, Credit Card, Debit Card, Net Banking, Cash on Delivery
    payment_status = models.CharField(max_length=50, default='Pending') # Pending, Paid, Failed
    delivery_status = models.CharField(max_length=50, default='Processing') # Processing, Packed, Shipped, Out for Delivery, Delivered, Cancelled

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "order_date": self.order_date,
            "total_amount": self.total_amount,
            "payment_method": self.payment_method,
            "payment_status": self.payment_status,
            "delivery_status": self.delivery_status,
        }

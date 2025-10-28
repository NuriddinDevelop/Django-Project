from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Customer(models.Model):
    user = models.OneToOneField(User, null=True, on_delete = models.CASCADE)
    name = models.CharField(max_length=100, verbose_name="Customer_Name", null=True)
    phone = models.CharField(max_length=20,verbose_name="Customer_Phone", null=True)
    email = models.EmailField(max_length=50, verbose_name="Customer_Email", null=True)
    date_created = models.DateTimeField(auto_now_add=True, null=True)
    customer_img = models.ImageField(null=True, default='', blank=True)

    def __str__(self):
        return self.name
    
class Tag(models.Model):
    name = models.CharField(max_length=100, verbose_name="Product_Tag", null=True)

    def __str__(self):
        return self.name
    
class Product(models.Model):
    CATEGORY =(
        ('Milk','Milk'),
        ('Meat','Meat'),
        ('Fruits','Fruits'),
        ('Vegitables', 'Vegitables'),
        ('Candies', 'Candies')
    )
    name = models.CharField(max_length=100, verbose_name="Product_Name", null=True)
    price = models.FloatField(null=True, verbose_name="Product_Price")
    category = models.CharField(null=True,verbose_name="Product_Category",max_length=50, choices=CATEGORY)
    description = models.TextField(null=True, verbose_name="Product_Description")
    date_created = models.DateTimeField(auto_now_add=True, null=True)
    tag = models.ManyToManyField(Tag, verbose_name="Product_Tag")


    def __str__(self):
        return self.name
    

class Order(models.Model):
    STATUS = (
        ('Pending','Pending'),
        ('Out Of Delivery','Out Of Delivery'),
        ('Delivered','Delivered'),
        )
    product = models.ForeignKey(Product, verbose_name= "Product_Name", on_delete=models.SET_NULL,null=True)
    customer = models.ForeignKey(Customer, verbose_name="Customer_Name", on_delete=models.SET_NULL, null=True)
    date_created = models.DateTimeField(auto_now_add=True, null=True)
    status = models.CharField(null=True, choices=STATUS, verbose_name="Order_Status")
    note = models.CharField(null=True, max_length=250, verbose_name="Order_Notes")
    
    def __str__(self):
        return self.status
    
class Text(models.Model):
    message = models.TextField(null=True)
    date_created = models.DateTimeField(auto_now_add=True, null=True)

    
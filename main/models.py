from django.contrib.auth.models import User
from django.db import models


CATEGORY_CHOICES = [
    ('men', 'Men'),
    ('women', 'Women'),
    ('kids', 'Kids'),
]

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    price = models.FloatField()
    description = models.TextField()
    image = models.CharField(max_length=100)  # e.g., "women1.jpg"
    
    

    stock = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.name} - {self.category}"




class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.quantity})"


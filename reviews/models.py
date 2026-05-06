from django.db import models
from django.contrib.auth.models import User
from products.models import products

class Review(models.Model):
    product = models.ForeignKey(products, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.product} ({self.rating}/5)"

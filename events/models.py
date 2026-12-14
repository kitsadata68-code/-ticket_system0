from django.db import models
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
def __str__(self):
    return self.name
class Event(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_tickets = models.IntegerField()
# Create your models here.

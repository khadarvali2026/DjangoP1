from django.db import models

# Create your models here.
class Book(models.Model):
    name=models.CharField(max_length=50)
    writer=models.CharField(max_length=50)
    quantity=models.PositiveIntegerField()
    Color=models.CharField(max_length=10)
    
    def __str__(self):
        return self.name
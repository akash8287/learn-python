from django.db import models

class Customer_details(models.Model):
    name = models.CharField(max_length=200)
    text = models.TextField()
    age  = models.IntegerField()
    
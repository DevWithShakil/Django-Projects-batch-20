from django.db import models


# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=20)
    city = models.CharField(max_length=100, default='Dhaka')

    def __str__(self):
        return self.name
    

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    pages = models.IntegerField(default=0)
    rating = models.IntegerField(default=5)
    is_favorite = models.BooleanField(default=False)
    summary = models.TextField(blank=True)
    added_on = models.DateField(auto_now_add=True)

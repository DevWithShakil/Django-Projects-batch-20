from django.contrib import admin
from .models import Student, Book
from library.models import Student, Book

# Register your models here.
admin.site.register(Student)
admin.site.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "rating", "is_favorite")
    list_filter = ("is_favorite", "rating")
    search_fields = ("title", "author")


# Create new student
# Student.objects.create(name="Rafi", age=12, grade="Class 8", city="Khulna")
# Student.objects.create(name="Mafi", age=15, grade="Class 10", city="Cumilla")

# Create new book
# Book.objects.create(title="Matilda", author="Roald Dahl", pages="240", rating=2)


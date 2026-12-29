from django.shortcuts import render, get_object_or_404
from .models import Book

# Create your views here.

def book_list(request):
    books = Book.objects.order_by("-rating")

    context = {
        "books": books,
        "heading": "My Book Collection"
    }
    return render(request, "library/book_list.html", context)

def favorite_books(request):
    books = Book.objects.filter(is_favorite = True)

    context = {
        "books": books,
        "heading": "My Favorite Books"
    }

    return render(request, "library/book_list.html", context)

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    return render(request, "library/book_detail.html", {"book": book})

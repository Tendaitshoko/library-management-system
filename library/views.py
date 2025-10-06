from django.shortcuts import render, get_object_or_404, redirect    
from.models import Book, Author

# Create your views here.
def index(request):
    total_books = Book.objects.count()
    available_books = Book.objects.filter(available = True).count()
    total_authors = Author.objects.count()
    context= {'total_books':total_books,
               'available_books':available_books,
               'total_authors':total_authors,
               }
    return render(request,'library/index.html',context)

def book_list(request):
    books = Book.objects.all()
    context = {
        'books': books,
    }
    return render(request, 'library/book_list.html',context)

def author_list(request):
    authors = Author.objects.all()
    context = {
        'authors': authors
    }
    return render(request, 'library/author_list.html',context)

def book_detail(request,book_id):
    book= get_object_or_404(Book,id=book_id)
    context={
        'book':book,
    }
    return render(request, 'library/book_detail.html',context)
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Book, Loan
from .forms import BookForm

def book_list(request):
    query = request.GET.get('q')
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | 
            Q(author__first_name__icontains=query) | 
            Q(author__last_name__icontains=query)
        ).distinct()
    else:
        books = Book.objects.all()
    
    return render(request, 'catalog/book_list.html', {'books': books})

@staff_member_required(login_url='login')
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    
    return render(request, 'catalog/book_form.html', {'form': form})

@staff_member_required(login_url='login')
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    
    return render(request, 'catalog/book_form.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('book_list')

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('book_list')
    else:
        form = UserCreationForm()
    
    return render(request, 'catalog/register.html', {'form': form})

@login_required
def borrow_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if not Loan.objects.filter(book=book, return_date__isnull=True).exists():
        Loan.objects.create(book=book, user=request.user)
    return redirect('book_list')

@login_required
def return_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    loan = Loan.objects.filter(book=book, user=request.user, return_date__isnull=True).first()
    if loan:
        loan.delete()
    return redirect('book_list')
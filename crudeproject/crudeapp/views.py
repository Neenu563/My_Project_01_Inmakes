from django.shortcuts import render,redirect
from.models import Book

# Create your views here.
def createbook(request):
    book=Book.objects.all()
    if request.method=='POST':
        title=request.POST.get('title')
        price=request.POST.get('price')
        book=Book(title=title,price=price)
        book.save()
    return render(request,'book.html',{'book':book})

# def bookview(request):
#     book=Book.objects.all()
#     return render(request,'bookview.html',{'book':book})

def detailsview(request,book_id):
    book=Book.objects.get(id=book_id)
    return render(request,'detailsview.html',{'book':book})

def updatebook(request,book_id):
    book=Book.objects.get(id=book_id)
    if request.method=='POST':
        title=request.POST.get('title')
        price=request.POST.get('price')
        book.title=title
        book.price=price
        book.save()
        return redirect('/')
    return render(request,'updatebook.html',{'book':book})

def deleteview(request,book_id):
    book=Book.objects.get(id=book_id)
    if request.method=='POST':
        book.delete()
        return redirect('/')
    return render(request,'deleteview.html',{'book':book})
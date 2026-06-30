from django.shortcuts import render
from library_app.models import Book

def FetchData(request):
    data=Book.objects.all()
    return render(request,"library_app/index.html",{"a":data})

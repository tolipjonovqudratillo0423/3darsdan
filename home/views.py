from django.shortcuts import render
from .models import House, Category
# Create your views here.

def home(request):
    return render(request,'index.html')
def properties(request):
    context = {
        "data":House.objects.filter(is_published = True),
        'category':Category.objects.all()
    }
    return render(request,'properties.html',context=context)
def contact(request):
    return render(request,"contact.html")
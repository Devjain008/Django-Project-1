from django.shortcuts import render,HttpResponse
from .models import Contact
from django.contrib import messages

# Create your views here.
def index(request):
    context={
        'variable':'This is the context variable',
        "ffff":'This is the context variable'
    }
    
    return render(request,'index.html',context)
    # return HttpResponse("This is the home page!")
def about(request):
    return render(request,'about.html')
def pricing(request):    
    return render(request,'pricing.html')
def contact(request):
    if(request.method=="POST"):
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        message=request.POST.get('message')
        print(name,email,phone,message)
        contact=Contact(name=name,email=email,phone=phone,message=message)
        contact.save()
        messages.success(request,'Your message has been sent!')
    return render(request,'contact.html')
def services(request):
    return render(request,'services.html')
def order(request):
    return render(request,'order.html')
def blog(request):
    
    return HttpResponse("This is the blog page!")
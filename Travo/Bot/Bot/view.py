from django.shortcuts import render
from django.shortcuts import redirect
import mysql.connector as mysql

def home(request):
    return render(request, 'home.html')
def login(request):
    return render(request, 'login.html')

def register(request):
    if request.method == "POST":
        name = request.POST.get("fullname")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")

        InfoTable.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            password=password
        )

    return render(request, "register.html")

def about(request):
    return render(request, 'about.html')
def chatbot(request):
    return render(request, 'chatbot.html')  


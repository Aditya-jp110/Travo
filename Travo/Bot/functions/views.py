
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
import mysql.connector as mysql
from streamlit import json
from django.contrib import messages
import json
from django.http import JsonResponse
from .service import get_gemini_response
# functions/views.py
from django.http import JsonResponse
from .models import infotable # Import your MySQL model

from django.shortcuts import render
from .models import infotable

def register(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")

        infotable.objects.create(
            fullname=fullname,
            email=email,
            mobile=mobile,
            password=password
        )

    return render(request, "register.html")
def about(request):
    return render(request, 'about.html')
def chatbot(request):
    return render(request, 'chatbot.html')  



def chat_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_message = data.get('message')
        
        # Service function ko call karo
        bot_reply = get_gemini_response(user_message)
        
        return JsonResponse({'reply': bot_reply})
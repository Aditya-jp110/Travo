from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.db import IntegrityError, transaction
from django.http import JsonResponse
from django.shortcuts import redirect, render
import json

from .forms import RegistrationForm
from .models import infotable
from .service import get_gemini_response


def register(request):
    form = RegistrationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        profile = form.save(commit=False)
        profile.password = make_password(form.cleaned_data["password"])
        try:
            with transaction.atomic():
                profile.save()
        except IntegrityError:
            if not infotable.objects.filter(email__iexact=profile.email).exists():
                raise
            form.add_error("email", "This email is already registered.")
        else:
            messages.success(request, "Registration completed.")
            return redirect("register")
    status = 400 if request.method == "POST" else 200
    return render(request, "register.html", {"form": form}, status=status)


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
"""
URL configuration for Bot project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from functions import views as func_views
from . import view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',view.home),
    path('login/',view.login),
    path('reg/', func_views.register),
    path('about/',view.about),
    path('chatbot/',view.chatbot), 
    path('func/', include('functions.urls')),   
    path('chat-api/', func_views.chat_api, name='chat_api'),
    path('register/', func_views.register, name='register'),
]

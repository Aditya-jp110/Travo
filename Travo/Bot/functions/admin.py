from django.contrib import admin
from .models import infotable

class InfoTableAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'email', 'mobile')

admin.site.register(infotable, InfoTableAdmin)
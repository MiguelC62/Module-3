# maps/admin.py
from django.contrib import admin
from .models import Capital

@admin.register(Capital)
class CapitalAdmin(admin.ModelAdmin):
    list_display = ('city', 'province', 'latitude', 'longitude', 'typology')
    search_fields = ('city', 'province')

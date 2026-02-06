from django.contrib import admin
from .models import Phone

@admin.register(Phone)
class Phone(admin.ModelAdmin):
    list_display = (
        'brand', 'model', 'ram', 'xotira',
        'narx', 'omborda_bormi'
    )
    list_filter = ('brand', 'omborda_bormi')
    search_fields = ('brand', 'model')

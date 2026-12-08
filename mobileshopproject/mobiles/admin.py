from django.contrib import admin
from .models import Mobile


@admin.register(Mobile)
class MobileAdmin(admin.ModelAdmin):
    list_display = ('id', 'model_name', 'brand', 'colour', 'price')
    search_fields = ('model_name', 'brand', 'colour')

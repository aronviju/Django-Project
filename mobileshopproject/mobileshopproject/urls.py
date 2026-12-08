"""
Main URL configuration for mobileshopproject.

All URLs of the "mobiles" app are included here, so the home page
opens at http://127.0.0.1:8000/
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('mobiles.urls')),
]

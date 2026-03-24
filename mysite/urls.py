from django.contrib import admin  # <--- THIS IS THE MISSING LINE
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home' ),
]
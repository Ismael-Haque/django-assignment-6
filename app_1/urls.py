from django.urls import path
from .views import app_1_view

urlpatterns = [
    path("", app_1_view, name="app-1"),
]

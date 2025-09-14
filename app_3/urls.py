from django.urls import path
from .views import app_3_view

urlpatterns = [
    path("app-3/", app_3_view, name="app-3"),
]

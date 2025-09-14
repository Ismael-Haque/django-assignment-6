from django.urls import path
from .views import app_2_view

urlpatterns = [
    path("app-2/", app_2_view, name="app-2"),
]

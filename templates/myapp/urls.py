from django.urls import path
from .views import form_view, about_view

urlpatterns = [
    path('form/', form_view),
    path('about/', about_view),
]
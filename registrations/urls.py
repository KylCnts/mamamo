from django.urls import path, include
from . import views

urlpatterns = [
    path('registrations/', views.registrations, name = "registrations"),
    path('registrations1/', views.registrations1, name = "registrations1"),
    path('registrations2/', views.registrations2, name = "registrations2"),
]
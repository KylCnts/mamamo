from django.urls import path, include
from . import views


urlpatterns = [
    path('accounts/', views.Account, name="accounts"),
    path('subject/', views.subject, name="subject"),
    path('teacher/', views.teacher, name="teacher"),
    path('payment/', views.payment, name="payment"),
    path('classroom/', views.classroom, name="classroom"),
    path('base/', views.base, name = "base"),
    path('editForm/', views.editForm, name= 'edit')
]
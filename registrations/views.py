from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def registrations(request):
    return HttpResponse("this is the registration")

def registrations1(request):
    return HttpResponse("this is another registration")

def registrations2(request):
    return HttpResponse("this is the last registration")



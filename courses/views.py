from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def courses(request):
    return HttpResponse("this is courses page")

def courses1(request):
    return HttpResponse("this is another courses page")

def courses2(request):
    return HttpResponse("this is the last courses page")


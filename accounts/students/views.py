from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def students(request):
    return HttpResponse("this is the student page")

def students1(request):
    return HttpResponse(" this is the another student page ")

def students2(request):
    return HttpResponse("this is the last student page")

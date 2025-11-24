from django.shortcuts import render
from django.http import HttpResponse
from .models import Payment, Accounts, Subjects, Classrooms, tAccount
from .forms import AccountsForm, SubjectsForm, ClassroomForm, teachAccountForm, PaymentForm


def Account(request):
    if request.method == 'POST':
        form = AccountsForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = AccountsForm()
    return render(request, 'accounts.html', {'form': form})

def subject(request):
    if request.method == 'POST':
        form = SubjectsForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = SubjectsForm()
    return render(request, 'subjects.html', {'form': form})

def teacher(request):
    if request.method == 'POST':
        form = teachAccountForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = teachAccountForm()
    return render(request, 'teacher.html', {'form': form})

def payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = PaymentForm()
    return render(request, 'payment.html', {'form': form})

def classroom(request):
    if request.method == 'POST':
        form = ClassroomForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = ClassroomForm()
    return render(request, 'classroom.html', {'form': form})

def editForm(request):
    email = tAccount.objects.all()
    if request.method == 'POST':
        form = ClassroomForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = ClassroomForm()
    return render(request, 'editForm.html', {'form': form})

def base(request):
    return render(request, 'base.html')


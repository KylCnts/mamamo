from django import forms
from .models import Accounts, Subjects, Classrooms, tAccount, Payment

class AccountsForm(forms.ModelForm):
    class Meta:
        model = Accounts
        fields = ["email", "password", "name", "yop", "status"]
        

class SubjectsForm(forms.ModelForm):
    class Meta:
        model = Subjects
        fields = ["sName", "sCode", "classroom", "units", "type"]

class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classrooms
        fields = ["building", "rNumber", "tSlots", "rType", "sList"]

class teachAccountForm(forms.ModelForm):
    class Meta:
        model = tAccount
        fields = ["email", "password", "subjects", "name", "position"]

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ["pId", "sName", "dop", "amount", "mode"]


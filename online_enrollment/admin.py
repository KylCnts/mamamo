from django.contrib import admin
from .models import testingDataBase, Accounts,Classrooms, tAccount, Payment, Subjects
# Register your models here.

admin.site.register(testingDataBase)
admin.site.register(Accounts)
admin.site.register(Classrooms)
admin.site.register(tAccount)
admin.site.register(Payment)
admin.site.register(Subjects)

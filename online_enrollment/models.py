from django.db import models

# Create your models here.
class testingDataBase(models.Model):
    first_name = models.CharField(max_length=100)

class Accounts(models.Model):
    email = models.CharField(max_length=100, null=True)
    password = models.CharField()
    name = models.CharField(max_length=100, null=True)
    yop = models.CharField(max_length=100, null=True)
    status = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f'{self.name}'

class Subjects(models.Model):
    sName = models.CharField(max_length=100, null=True)
    sCode = models.CharField(max_length=100)
    classroom = models.CharField(max_length=100, null=True)
    units = models.IntegerField()
    type = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f'{self.sName}'

class Classrooms(models.Model):
    building = models.CharField(max_length=100, null=True)
    rNumber = models.IntegerField()
    tSlots = models.CharField(max_length=100)
    rType = models.CharField(max_length=100, null=True)
    sList = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f'{self.building}'

class tAccount(models.Model):
    email = models.CharField(max_length=100, null=True)
    password = models.CharField()
    subjects = models.CharField(max_length=100, null=True)
    name = models.CharField(max_length=100, null=True)
    position = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f'{self.name}'

class Payment(models.Model):
    pId = models.CharField(max_length=100)
    sName = models.CharField(max_length=100, null=True)
    dop = models.CharField(max_length=100, null=True)
    amount = models.IntegerField()
    mode = models.CharField(max_length=100, null=True)
    def __str__(self):
        return f'{self.sName}'
from django.db import models

# Create your models here.

class Employee(models.Model):
    eno = models.IntegerField()
    ename = models.CharField(max_length=100)
    esalary = models.FloatField()

    def __str__(self):
        return self.ename
    
class User(models.Model):
    username = models.CharField(max_length=20,primary_key=True)
    password = models.CharField(max_length=20)
    realname = models.CharField(max_length=50)

    def __str__(self):
        return self.username
    
# class Student(models.Model):
#     studentname = models.CharField(max_length=15,primary_key=True)
#     password = models.CharField()
#     studentusername = models.CharField()
    
    
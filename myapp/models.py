from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Authority(models.Model):
    name=models.CharField(max_length=50)
    description=models.CharField(max_length=300)
    logo=models.CharField(max_length=400)
    email=models.CharField(max_length=50)
    post=models.CharField(max_length=50)
    place=models.CharField(max_length=50)
    phonenumber=models.CharField(max_length=50)
    district=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    USER=models.OneToOneField(User,on_delete=models.CASCADE)

class Users(models.Model):
    photo=models.CharField(max_length=400)
    name=models.CharField(max_length=50)
    gender=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    phonenumber=models.CharField(max_length=50)
    USER=models.OneToOneField(User,on_delete=models.CASCADE)

class Complaint(models.Model):
    data=models.CharField(max_length=50)
    complaint=models.CharField(max_length=50)
    status=models.CharField(max_length=50)
    reply=models.CharField(max_length=50)
    AUTHORITY=models.ForeignKey(Authority,on_delete=models.CASCADE)
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)

class Review(models.Model):
    date=models.CharField(max_length=50)
    review=models.CharField(max_length=50)
    rating=models.CharField(max_length=50)
    USERS=models.ForeignKey(Users,on_delete=models.CASCADE)





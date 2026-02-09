import smtplib
from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, logout, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect


# Create your views here.
from myapp.models import *


def login_get(request):
    return render(request,'loginindex.html')

def login_post(request):
    username=request.POST["username"]
    password=request.POST["password"]

    user=authenticate(request,username=username,password=password)
    if user is not None:
        login(request,user)
        if user.groups.filter(name='admin').exists():
            return redirect("/myapp/admin_home/")
        elif user.groups.filter(name='Authority').exists():
            return redirect("/myapp/authorityhome/")
        elif user.groups.filter(name='Users').exists():
            return redirect("/myapp/u_userindex_get/")
        else:
            messages.warning(request,"user not found")
            return redirect("/myapp/login_get/")
    else:
        messages.warning(request,"invalid username or password ")
        return redirect("/myapp/login_get/")



def admin_home(request):
    return render(request,'admin/adminidex.html')


@login_required(login_url='/myapp/login_get/')
def addauthority_get(request):
    return render(request,'admin/addauthority.html')



@login_required(login_url='/myapp/login_get/')
def addauthority_post(request):
    name=request.POST['name']
    description=request.POST['description']
    logo=request.FILES['logo']
    email=request.POST['email']
    post=request.POST['post']
    place=request.POST['place']
    phonenumber=request.POST['phonenumber']
    district=request.POST['district']
    state=request.POST['state']

    if User.objects.filter(username=email).exists():
        messages.error(request,"email already exist")
        return redirect("/myapp/addauthority_get/")

    user=User.objects.create_user(username=email,password=phonenumber)
    user.groups.add(Group.objects.get(name="authority"))

    fs=FileSystemStorage()
    date=datetime.now().strftime("%y%m%d-%H%M%S")+".jpg"
    fs.save(date,logo)
    path=fs.url(date)
    a=Authority()
    a.name=name
    a.description=description
    a.logo=path
    a.email=email
    a.post=post
    a.place=place
    a.phonenumber=phonenumber
    a.district=district
    a.state=state
    a.USER=user
    a.save()
    messages.success(request,'added successfully')
    return redirect("/myapp/addauthority_get/")


@login_required(login_url='/myapp/login_get/')
def changepassword_get(request):
    return render(request,'admin/changepassword.html')

@login_required(login_url='/myapp/login_get/')
def changepassword_post(request):
    confirmpassword=request.POST['confirmpassword']
    currentpassword=request.POST['currentpassword']
    newpassword=request.POST['newpassword']
    user=request.user
    if user.check_password(currentpassword):
        if newpassword==confirmpassword:
            user.set_password(newpassword)
            user.save()
            messages.success(request,"password updated successfully")
            return redirect("/myapp/login_get/")
        else:
            messages.success(request, "new password and confirm password doesnt match")
            return redirect("/myapp/changepassword_get/")
    else:
        messages.success(request, "current password doesnt match")
        return redirect("/myapp/changepassword_get/")

@login_required(login_url='/myapp/login_get/')
def editauthority_get(request,id):
    data=Authority.objects.get(id=id)
    return render(request,'admin/editauthority.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def editauthority_post(request):
    name = request.POST['name']
    description = request.POST['description']
    email = request.POST['email']
    post = request.POST['post']
    place = request.POST['place']
    phonenumber = request.POST['phonenumber']
    district = request.POST['district']
    state = request.POST['state']
    id = request.POST['id']
    a = Authority.objects.get(id=id)

    if 'logo' in request.FILES:

        logo = request.FILES['logo']

        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d-%H%M%S") + ".jpg"
        fs.save(date, logo)
        path = fs.url(date)
        a.logo = path
        a.save()

    User.objects.filter(id=a.USER.id).update(username=email)
    a.name = name
    a.description = description
    a.email = email
    a.post = post
    a.place = place
    a.phonenumber = phonenumber
    a.district = district
    a.state = state
    a.save()
    messages.success(request, 'updated successfully')
    return redirect("/myapp/viewauthority_get/")

@login_required(login_url='/myapp/login_get/')
def deleteauthority_get(request,id):
    User.objects.get(id=id).delete()
    messages.success(request, 'deleted successfully')
    return redirect("/myapp/viewauthority_get/")

@login_required(login_url='/myapp/login_get/')
def viewauthority_get(request):
    data=Authority.objects.all()
    return render(request,'admin/viewauthority.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def viewcomplaint_get(request):
    data=Complaint.objects.all()
    return render(request,'admin/viewcomplaint.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def viewreview_get(request):
    data=Review.objects.all()
    return render(request,'admin/viewreview.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def viewuser_get(request):
    data=Users.objects.all()
    return render(request,'admin/viewusers.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def logout_get(request):
    logout(request)
    return redirect("/myapp/login_get/")


#Authority


def authorityhome(request):
    return render(request,'authority/authorityindex.html')

@login_required(login_url='/myapp/login_get/')
def a_changepassword_get(request):
    return render(request,'authority/changepassword.html')

@login_required(login_url='/myapp/login_get/')
def a_changepassword_post(request):
    confirmpassword = request.POST['confirmpassword']
    currentpassword = request.POST['currentpassword']
    newpassword = request.POST['newpassword']
    user = request.user
    if user.check_password(currentpassword):
        if newpassword == confirmpassword:
            user.set_password(newpassword)
            user.save()
            messages.success(request, "password updated successfully")
            return redirect("/myapp/login_get/")
        else:
            messages.success(request, "new password and confirm password doesnt match")
            return redirect("/myapp/changepassword_get/")
    else:
        messages.success(request, "current password doesnt match")
        return redirect("/myapp/changepassword_get/")


@login_required(login_url='/myapp/login_get/')
def a_viewcomplaint_get(request):
    data=Complaint.objects.filter(AUTHORITY__USER=request.user)
    return render(request,'authority/viewcomplaint.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def a_sentreply_get(request,id):
    data=Complaint.objects.get(id=id)
    return render(request,'authority/sentreply.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def a_sentreply_post(request):
    id=request.POST['id']
    reply=request.POST['Reply']

    obj=Complaint.objects.get(id=id)
    obj.reply=reply
    obj.status='replied'
    obj.save()
    messages.success(request,"Reply send successfully")
    return redirect('/myapp/a_viewcomplaint_get/')

@login_required(login_url='/myapp/login_get/')
def viewprofile_get(request):
    data=Authority.objects.get(USER=request.user)
    return render(request,'authority/viewprofile.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def a_viewreview_get(request):
    data=Review.objects.all()
    return render(request,'authority/viewreview.html',{'data':data})


#User


def u_userindex_get(request):
    return render(request,'user/userindex.html')

@login_required(login_url='/myapp/login_get/')
def u_changepassword_get(request):
    return render(request,'User/changepassword.html')

@login_required(login_url='/myapp/login_get/')
def u_changepassword_post(request):
    confirmpassword = request.POST['confirmpassword']
    currentpassword = request.POST['currentpassword']
    newpassword = request.POST['newpassword']
    user = request.user
    if user.check_password(currentpassword):
        if newpassword == confirmpassword:
            user.set_password(newpassword)
            user.save()
            messages.success(request, "password updated successfully")
            return redirect("/myapp/login_get/")
        else:
            messages.success(request, "new password and confirm password doesnt match")
            return redirect("/myapp/u_changepassword_get/")
    else:
        messages.success(request, "current password doesnt match")
        return redirect("/myapp/u_changepassword_get/")

@login_required(login_url='/myapp/login_get/')
def editprofile_get(request):
    data=Users.objects.get(USER=request.user)
    return render(request,'User/editprofile.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def editprofile_post(request):
    name = request.POST['name']
    email = request.POST['email']
    phonenumber = request.POST['phone']
    gender = request.POST['gender']
    id = request.POST['id']


    obj = Users.objects.get(id=id)

    if 'photo' in request.FILES:
        uploadphoto = request.FILES['photo']

        fs = FileSystemStorage()
        date = datetime.now().strftime("%y%m%d-%H%M%S") + ".jpg"
        fs.save(date, uploadphoto)
        path = fs.url(date)
        obj.photo = path
        obj.save()

    user=obj.USER
    user.username=email
    user.save()

    obj.name = name
    obj.gender = gender
    obj.email = email
    obj.phonenumber = phonenumber
    obj.save()
    messages.success(request,'profile edited successfully')
    return redirect('/myapp/u_viewprofile_get/#a')

@login_required(login_url='/myapp/login_get/')
def sentcomplaint_get(request):
    data=Authority.objects.all()
    return render(request,'User/sentcomplaint.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def sentcomplaint_post(request):
    complaint=request.POST['complaint']
    authority=request.POST['authority']

    obj=Complaint()
    obj.data=datetime.now().today()
    obj.complaint=complaint
    obj.status='pending'
    obj.reply='pending'
    obj.AUTHORITY_id=authority
    obj.USERS=Users.objects.get(USER=request.user)
    obj.save()
    messages.success(request,"Complaint sended successfully")
    return redirect('/myapp/viewaction_get/')

@login_required(login_url='/myapp/login_get/')
def sentreview_get(request):
    return render(request,'User/sentreview.html')

@login_required(login_url='/myapp/login_get/')
def sentreview_post(request):
    rating=request.POST['rating']
    review=request.POST['review']
    obj=Review()
    obj.review=review
    obj.rating=rating
    obj.date=datetime.now().today()
    obj.USERS=Users.objects.get(USER=request.user)
    obj.save()
    messages.success(request,"review sended successfully")
    return redirect('/myapp/u_userindex_get/')


def signup_get(request):
    return render(request,'User/signup.html')

def signup_post(request):
    name=request.POST['name']
    email=request.POST['email']
    phonenumber=request.POST['phone']
    gender=request.POST['gender']
    uploadphoto=request.FILES['photo']
    password=request.POST['password']
    confirmpassword=request.POST['confirm_password']

    if password!=confirmpassword:
        messages.warning(request,'password and current password are not equal')
        return redirect('/myapp/signup_get/')

    if User.objects.filter(username=email).exists():
        messages.warning(request,"email already exist")
        return redirect('/myapp/signup_get/')

    user=User.objects.create_user(username=email,password=password)
    user.groups.add(Group.objects.get(name='Users'))
    user.save()

    fs = FileSystemStorage()
    date = datetime.now().strftime("%y%m%d-%H%M%S") + ".jpg"
    fs.save(date, uploadphoto)
    path = fs.url(date)

    obj=Users()
    obj.photo=path
    obj.name=name
    obj.gender=gender
    obj.email=email
    obj.phonenumber=phonenumber
    obj.USER=user
    obj.save()
    messages.success(request,"signup succssfully")
    return redirect('/myapp/login_get/')

@login_required(login_url='/myapp/login_get/')
def viewaction_get(request):
    data=Complaint.objects.filter(USERS__USER=request.user)
    return render(request,'User/viewaction.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def u_viewauthority_get(request):
    data=Authority.objects.all()
    return render(request,'User/viewauthority.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def u_viewprofile_get(request):
    data=Users.objects.get(USER=request.user)
    return render(request,'User/viewprofile.html',{'data':data})

def forgotpassword_get(request):
    return render(request,'forogotpassword.html')


def forgotpassword_post(request):


    email=request.POST['email']

    if User.objects.filter(username=email).exists():

        import random
        new_pass = random.randint(00000, 99999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("ngocomplaintbox@gmail.com", "vwlbiwcweejzobnr")  # App Password
        to = email
        subject = "Your New Password"
        body = "Hello Ngo App user Your New Password is " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
        server.quit()

        user = User.objects.get(username=email)
        user.set_password(str(new_pass))
        user.save()

        return redirect('/myapp/login_get/')
    else:
        messages.warning(request, 'email not  exists')
        return redirect('/myapp/forgotpassword_get/')




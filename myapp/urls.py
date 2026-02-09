"""ngo_complaint URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
"""
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('login_post/',views.login_post),
    path('admin_home/',views.admin_home),
    path('addauthority_get/',views.addauthority_get),
    path('addauthority_post/',views.addauthority_post),
    path('changepassword_get/',views.changepassword_get),
    path('changepassword_post/',views.changepassword_post),
    path('editauthority_get/<id>',views.editauthority_get),
    path('deleteauthority_get/<id>',views.deleteauthority_get),
    path('editauthority_post/',views.editauthority_post),
    path('viewauthority_get/',views.viewauthority_get),
    path('viewcomplaint_get/',views.viewcomplaint_get),
    path('viewreview_get/',views.viewreview_get),
    path('viewuser_get/',views.viewuser_get),
    path('logout_get/',views.logout_get),



    #Authority

    path('a_changepassword_get/',views.a_changepassword_get),
    path('a_changepassword_post/',views.a_changepassword_post),
    path('a_viewcomplaint_get/',views.a_viewcomplaint_get),
    path('a_sentreply_get/<id>',views.a_sentreply_get),
    path('a_sentreply_post/',views.a_sentreply_post),
    path('viewprofile_get/',views.viewprofile_get),
    path('a_viewreview_get/',views.a_viewreview_get),
    path('authorityhome/',views.authorityhome),




    #User


    path('u_changepassword_get/',views.u_changepassword_get),
    path('u_changepassword_post/',views.u_changepassword_post),
    path('editprofile_get/',views.editprofile_get) ,
    path('editprofile_post/',views.editprofile_post) ,
    path('sentcomplaint_get/',views.sentcomplaint_get),
    path('sentreview_get/',views.sentreview_get),
    path('sentreview_post/',views.sentreview_post),
    path('sentcomplaint_post/',views.sentcomplaint_post),
    path('signup_get/',views.signup_get),
    path('u_userindex_get/',views.u_userindex_get),
    path('signup_post/',views.signup_post),
    path('viewaction_get/',views. viewaction_get),
    path('u_viewauthority_get/',views.u_viewauthority_get),
    path('u_viewprofile_get/',views.u_viewprofile_get),
    path('forgotpassword_get/',views.forgotpassword_get),
    path('forgotpassword_post/',views.forgotpassword_post),




   ]





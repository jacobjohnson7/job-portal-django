from django.urls import path
from . import views 
urlpatterns=[
    path('', views.home, name='home'),
    path('employerlogin/', views.employerlogin, name='employerlogin'),
    path('employerregister/', views.employerregister, name='employerregister'),
    path('employerwelcome/', views.employerwelcome, name='employerwelcome'),
    path('employerlogout/', views.employerlogout, name='employerlogout'),
    path('addjob/', views.post_job, name='addjob'),
    path('updatejob/<int:id>/', views.updatejob, name='updatejob'),
    path('deletejob/<int:id>/', views.deletejob, name='deletejob'),
    path('viewjob/', views.viewjob, name='viewjob'),


    path('employeregister/', views.employeregister, name='employeregister'),
    path('employelogin/', views.employelogin, name='employelogin'),
    path('employewelcome/', views.employewelcome, name='employewelcome'),
    path('employe/logout/', views.employelogout, name='employelogout'),
    path('employeprofile/', views.employeprofile, name='employeprofile'),
    path('applyjob/<int:id>/', views.applyjob, name='applyjob'),


    path('adminlogin/', views.adminlogin, name='adminlogin'),
    path('admindashboard/', views.admindashboard, name='admindashboard'),
    path('approvejob/<int:id>/', views.approvejob, name='approvejob'),
    path('adminlogout/', views.adminlogout, name='adminlogout'),
]
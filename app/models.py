from django.db import models

from django.db import models

class employer(models.Model):
    name = models.CharField(max_length=50)
    mobile = models.IntegerField()
    email = models.EmailField()
    password = models.CharField(max_length=128)
    company = models.CharField(max_length=50)
    image = models.ImageField(upload_to='employer_images/', null=True, blank=True)  
    

class Job(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    salary = models.CharField(max_length=100)
    description = models.TextField()   
    employer = models.ForeignKey(employer, on_delete=models.CASCADE)
    
    is_approved = models.BooleanField(default=False)  



class employe(models.Model):
    name = models.CharField(max_length=50)
    mobile = models.IntegerField()
    email = models.EmailField()
    password = models.CharField(max_length=128)
    gender = models.CharField(max_length=10)
    location = models.CharField(max_length=100) 
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)  
    image = models.ImageField(upload_to='employer_images/', null=True, blank=True) 


class Application(models.Model):
    user = models.ForeignKey(employe, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    cover_letter = models.TextField()
    resume = models.FileField(upload_to='applications/', null=True, blank=True)
    applied_at = models.DateTimeField(auto_now_add=True)
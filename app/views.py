from urllib import request

from django.shortcuts import render, redirect, get_object_or_404

from django.contrib import messages
from django.http import HttpResponse
from app.models import employer,Job,employe,Application


def home(request):
    jobs = Job.objects.filter(is_approved=True)

    return render(request, 'home.html', {
        'jobs': jobs
    })



def employerregister(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        password = request.POST.get('password')
        company = request.POST.get('company')
        image = request.FILES.get('image')   

        if employer.objects.filter(email=email).exists():
            messages.error(request, "User already exists")
            return redirect('employerregister')

        employer.objects.create(
            name=name,
            mobile=mobile,
            email=email,
            password=password,
            company=company,
            image=image
        )

        return redirect('employerlogin')

    return render(request, 'employerregister.html')



def employerlogin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            data = employer.objects.get(email=email)   
            if data.password == password:
                request.session['member.id'] = data.id
                return redirect('employerwelcome')
            else:
                messages.error(request, "Invalid password")
        except employer.DoesNotExist:
            messages.error(request, "User not found")

    return render(request, 'employerlogin.html')



def employerwelcome(request):
    user_id = request.session.get('member.id')

    if not user_id:
        return redirect('employerlogin')

    emp = employer.objects.get(id=user_id)

    
    jobs = Job.objects.filter(employer=emp)

    return render(request, 'employerwelcome.html', {
        'name': emp,
        'jobs': jobs
    })



def employerlogout(request):
    request.session.flush()
    return redirect('employerlogin')


def post_job(request):
    if not request.session.get('member.id'):
        return redirect('employerlogin')

    if request.method == 'POST':
        title = request.POST.get('title')
        company = request.POST.get('company')
        location = request.POST.get('location')
        salary = request.POST.get('salary')
        description = request.POST.get('description')

        emp = employer.objects.get(id=request.session['member.id'])

        Job.objects.create(
            title=title,
            company=company,
            location=location,
            salary=salary,
            description=description,
            employer=emp
        )

        messages.success(request, "Job posted successfully!")
        return redirect('employerwelcome')

    return render(request, 'addjob.html')


def updatejob(request, id):
    if not request.session.get('member.id'):
        return redirect('employerlogin')

    data = Job.objects.get(id=id)

    if request.method == 'POST':
        data.title = request.POST.get('title')
        data.company = request.POST.get('company')
        data.location = request.POST.get('location')
        data.salary = request.POST.get('salary')
        data.description = request.POST.get('description')

        data.save()
        return redirect('employerwelcome')

    return render(request, 'updatejob.html', {'job': data})



def deletejob(request,id):
    data=Job.objects.get(id=id)
    data.delete()
    return redirect('employerwelcome')



def viewjob(request):
    if not request.session.get('member.id'):
        return redirect('employerlogin')

    emp = employer.objects.get(id=request.session['member.id'])
    jobs = Job.objects.filter(employer=emp)

    return render(request, 'viewjob.html', {'jobs': jobs})




def employeregister(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        password = request.POST.get('password')
        gender = request.POST.get('gender')
        location = request.POST.get('location')     
        resume = request.FILES.get('resume')    
        image = request.FILES.get('image')   

        if employe.objects.filter(email=email).exists():
            messages.error(request, "User already exists")
            return redirect('employeregister')

        employe.objects.create(
            name=name,
            mobile=mobile,
            email=email,
            password=password,
            gender=gender,
            location=location,
            resume=resume,
            image=image
        )

        return redirect('employelogin')

    return render(request, 'employeregister.html')



def employelogin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            data = employe.objects.get(email=email)

            if data.password == password:
                request.session['emp_id'] = data.id   
                request.session.modified = True       
                return redirect('employewelcome')

            else:
                messages.error(request, "Invalid password")

        except employe.DoesNotExist:
            messages.error(request, "User not found")

    return render(request, 'employelogin.html')


def employewelcome(request):
    user_id = request.session.get('emp_id')

    if not user_id:
        return redirect('employelogin')

    user = employe.objects.get(id=user_id)

    
    jobs = Job.objects.filter(is_approved=True)

    
    query = request.GET.get('q')
    location = request.GET.get('location')
    salary = request.GET.get('salary')

    if query:
        jobs = jobs.filter(title__icontains=query)

    if location:
        jobs = jobs.filter(location__icontains=location)

    if salary:
        jobs = jobs.filter(salary__icontains=salary)

    
    applied_jobs = Application.objects.filter(user=user)\
                                      .values_list('job_id', flat=True)

    return render(request, 'employewelcome.html', {
        'user': user,
        'jobs': jobs,
        'applied_jobs': applied_jobs
    })
def employeprofile(request):
  
    user_id = request.session.get('emp_id')
    if not user_id:
        return redirect('employelogin')
    user = employe.objects.get(id=user_id)

    if request.method == 'POST':
        
        user.name = request.POST.get('name')
        user.mobile = request.POST.get('mobile')
        user.email = request.POST.get('email')
        user.gender = request.POST.get('gender')
        user.location = request.POST.get('location')

       
        if request.FILES.get('resume'):
            user.resume = request.FILES.get('resume')

        
        if request.FILES.get('image'):
            user.image = request.FILES.get('image')

        user.save()

        return redirect('employewelcome')

    return render(request, 'employeprofile.html', {'user': user})



def employelogout(request):
    request.session.flush()   
    return redirect('home')


def applyjob(request, id):
    user_id = request.session.get('emp_id')

    if not user_id:
        return redirect('employelogin')

    user = get_object_or_404(employe, id=user_id)
    job = get_object_or_404(Job, id=id)

    
    already_applied = Application.objects.filter(user=user, job=job).exists()

    if request.method == 'POST':
        if already_applied:
            messages.warning(request, "You already applied for this job!")
            return redirect('employewelcome')

        cover_letter = request.POST.get('cover_letter')
        resume = request.FILES.get('resume')

        Application.objects.create(
            user=user,
            job=job,
            cover_letter=cover_letter,
            resume=resume
        )

        messages.success(request, "Application submitted successfully!")
        return redirect('employewelcome')

    return render(request, 'applyjob.html', {
        'user': user,
        'job': job,
        'already_applied': already_applied
    })




def adminlogin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        
        if username == "admin" and password == "admin123":
            request.session['admin'] = True
            return redirect('admindashboard')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'adminlogin.html')


def admindashboard(request):
    if not request.session.get('admin'):
        return redirect('adminlogin')

    jobs = Job.objects.all().order_by('-id')

    return render(request, 'admin_dashboard.html', {
        'jobs': jobs
    })


def approvejob(request, id):
    if not request.session.get('admin'):
        return redirect('adminlogin')

    job = Job.objects.get(id=id)
    job.is_approved = True
    job.save()

    return redirect('admindashboard')


def adminlogout(request):
    request.session.flush()
    return redirect('home')
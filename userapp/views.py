from django.shortcuts import render,redirect
from . forms import RegisterForm,ProfileForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from jobapp.models import Job
from applicationapp.models import JobApplication
from .ai_utils import extract_skills

# Create your views here.
def register_view(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST,request.FILES)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = RegisterForm()

    return render(request,'users/register.html',{'form': form})


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)

        if user:

            login(request, user)

            if user.role == 'recruiter':
                return redirect('recruiter_dashboard')

            else:
                return redirect('jobseeker_dashboard')

        return render(request,'users/login.html',{'error': 'Invalid Username or Password'})

    return render(request, 'users/login.html')
    

def home(request):
        return render(request,'users/home.html')


def logout_view(request):

    logout(request)

    return redirect('login')


@login_required
def recruiter_dashboard(request):

    total_jobs = Job.objects.filter(recruiter=request.user).count()

    total_applicants = JobApplication.objects.filter(job__recruiter=request.user).count()

    context = {
        'total_jobs': total_jobs,
        'total_applicants': total_applicants,
    }

    return render(request,'users/recruiter_dashboard.html',context)


@login_required
def jobseeker_dashboard(request):

    total_applications = JobApplication.objects.filter(applicant=request.user).count()

    context = {
        'total_applications': total_applications
    }

    return render(request,'users/jobseeker_dashboard.html',context)

@login_required
def profile_view(request):

    return render(request,'users/profile.html')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import ProfileForm
from .ai_utils import extract_skills


@login_required
def edit_profile(request):

    if request.method == 'POST':

        form = ProfileForm(request.POST,request.FILES,instance=request.user)

        if form.is_valid():

            user = form.save(commit=False)

            # AI Skill Extraction
            if user.resume:

                try:

                    skills = extract_skills(
                        user.resume.path
                    )

                    user.skills = ", ".join(skills)

                except Exception as e:

                    print(e)

                    user.skills = ""

            user.save()

            return redirect('profile')

    else:

        form = ProfileForm(instance=request.user)

    return render(request,'users/edit_profile.html',{'form': form})
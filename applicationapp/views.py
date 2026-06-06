from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import JobApplication
from jobapp.models import Job
from jobapp.ai_matcher import calculate_match

# Create your views here.
@login_required
def apply_job(request, job_id):

    if request.user.role != 'jobseeker':

        return redirect('home')

    job = Job.objects.get(id=job_id)

    JobApplication.objects.get_or_create(applicant=request.user,job=job)

    return redirect('my_applications')



@login_required
def my_applications(request):

    applications = JobApplication.objects.filter(applicant=request.user)

    return render(request,'applications/my_applications.html',{'applications': applications})

@login_required
def view_applicants(request, job_id):

    job = Job.objects.get(id=job_id)

    applications = JobApplication.objects.filter(job=job)

    ranked_applicants = []

    for application in applications:

        applicant = application.applicant

        score = 0

        if applicant.skills and job.required_skills:

            score = calculate_match(applicant.skills,job.required_skills)

        ranked_applicants.append({'application': application,'score': score})


        print("Applicant Skills:", applicant.skills)
        print("Job Skills:", job.required_skills)
        print("Score:", score)

    ranked_applicants.sort(key=lambda x: x['score'],reverse=True)

    context = {
        'job': job,
        'ranked_applicants': ranked_applicants
    }

    return render(request,'applications/view_applicants.html',context)
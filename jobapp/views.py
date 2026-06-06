from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .forms import JobForm
from . models import Job
from .ai_matcher import calculate_match
# Create your views here.

@login_required
def create_job(request):

    if request.user.role != 'recruiter':

        return redirect('home')

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(commit=False)

            job.recruiter = request.user

            job.save()

            return redirect('recruiter_dashboard')

    else:

        form = JobForm()

    return render(request,'jobs/create_job.html',{'form': form})



@login_required
def my_jobs(request):

    jobs = Job.objects.filter(recruiter=request.user)

    return render(request,'jobs/my_jobs.html',{'jobs': jobs})



@login_required
def job_list(request):

    query = request.GET.get('q')

    jobs = Job.objects.all()

    if query:

        jobs = jobs.filter(title__icontains=query)

    return render(request,'jobs/job_list.html',{'jobs': jobs})



@login_required
def job_detail(request, id):

    job = Job.objects.get(id=id)

    match_score = None

    if request.user.role == 'jobseeker':

        if request.user.skills and job.required_skills:

            match_score = calculate_match(request.user.skills,job.required_skills)

    context = {
        'job': job,
        'match_score': match_score
    }

    return render(request,'jobs/job_detail.html',context)


@login_required
def edit_job(request, pk):

    job = Job.objects.get(id=pk)

    if request.method == 'POST':

        form = JobForm(request.POST, instance=job)

        if form.is_valid():

            form.save()

            return redirect('my_jobs')

    else:

        form = JobForm(instance=job)

    return render(request,'jobs/edit_job.html',{'form': form})


@login_required
def delete_job(request, pk):

    job = Job.objects.get(id=pk)

    job.delete()

    return redirect('my_jobs')
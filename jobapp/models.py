from django.db import models
from userapp.models import User

# Create your models here.

from django.db import models
from userapp.models import User


class Job(models.Model):

    recruiter = models.ForeignKey(User,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    company = models.CharField(max_length=200)

    location = models.CharField(max_length=200)

    salary = models.IntegerField()

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    required_skills = models.TextField(blank=True,null=True)



    def __str__(self):

        return self.title

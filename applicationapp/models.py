from django.db import models
from userapp.models import User
from jobapp.models import Job


class JobApplication(models.Model):

    applicant = models.ForeignKey(User,on_delete=models.CASCADE)

    job = models.ForeignKey(Job,on_delete=models.CASCADE)

    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        unique_together = ('applicant','job')

    def __str__(self):

        return f"{self.applicant.username} applied for {self.job.title}"
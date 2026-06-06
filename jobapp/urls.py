from django.urls import path
from . import views

urlpatterns = [
    path('create/',views.create_job,name='create_job'),
    path('my-jobs/',views.my_jobs,name='my_jobs'),
    path('all-jobs/',views.job_list,name='job_list'),
    path('detail/<int:id>/',views.job_detail,name='job_detail'),
    path('edit/<int:pk>/',views.edit_job,name='edit_job'),
    path('delete/<int:pk>/',views.delete_job,name='delete_job'),
]
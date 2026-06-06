from . import views
from django.urls import path

urlpatterns = [
    path('',views.home,name='home'),
    path('register/',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('recruiter-dashboard/',views.recruiter_dashboard,name='recruiter_dashboard'),
    path('jobseeker-dashboard/',views.jobseeker_dashboard,name='jobseeker_dashboard'),
    path('profile/',views.profile_view,name='profile'),
    path('edit-profile/',views.edit_profile,name='edit_profile'),
    
]

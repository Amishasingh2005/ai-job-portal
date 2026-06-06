from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from django.forms import ModelForm

class RegisterForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'role',
            'phone',
            'profile_picture',
            'resume',
            'password1',
            'password2'
        ]



class ProfileForm(ModelForm):

    class Meta:

        model = User

        fields = [
            'email',
            'phone',
            'profile_picture',
            'resume'
        ]      
from django import forms
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from .models import CustomUser,Comment

class RegistrationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username','password1','password2']

class LoginForm(AuthenticationForm):
    class Meta:
        model = CustomUser
        fields = ['username','password']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
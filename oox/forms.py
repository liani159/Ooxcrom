from django import forms
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth.forms import UserCreationForm
from .models import PDFFile


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username","password1", "password2"]

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get("username")
        password = cleaned_data.get("password")

        user = authenticate(username=username, password=password)

        if user is None:
            raise forms.ValidationError("Identifiants incorrects")
        
        self.user = user
        return cleaned_data
    

class PDFUploadForm(forms.ModelForm):

    class Meta:
        model = PDFFile
        fields = ["file"]

    def clean_file(self):
        file = self.cleaned_data["file"]

        if not file.name.endswith(".pdf"):
            raise forms.ValidationError("Only PDF files are allowed.")

        if file.size > 10 * 1024 * 1024:
            raise forms.ValidationError("File too large (max 10MB).")

        return file
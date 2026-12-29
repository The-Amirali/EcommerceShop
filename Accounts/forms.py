from django import forms
from Accounts.models import User

class UserRegisterForm(forms.Form):
    email = forms.EmailField(label = 'Email Address', widget=forms.EmailInput(attrs={'class': 'form-control'} ))
    password = forms.CharField(label = 'Password', widget = forms.PasswordInput(attrs={'class': 'form-control'}))
    full_name = forms.CharField(label = 'Full Name', widget = forms.TextInput(attrs={'class': 'form-control'}))
    phone_number = forms.CharField(max_length=11, label = 'Phone Number', widget = forms.TextInput(attrs={'class': 'form-control'}))

    def clean_email(self):
        email = self.cleaned_data['email']
        user = User.objects.filter(email=email).exists()
        if user:
            raise forms.ValidationError("Email already exists")
        return email

    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        user = User.objects.filter(phone_number=phone_number).exists()
        if user:
            raise forms.ValidationError("Phone number already exists")
        return phone_number

class UserLoginForm(forms.Form):
    phone_number = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label = 'Password', widget = forms.PasswordInput(attrs={'class': 'form-control'}))


class VerifyCodeForm(forms.Form):
    code = forms.IntegerField(label = 'Code', widget=forms.NumberInput(attrs={'class': 'form-control'}))
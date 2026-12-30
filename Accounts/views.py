import random
from imaplib import IMAP4_SSL
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views import View
# from utils import send_otp_code
from .forms import UserRegisterForm,VerifyCodeForm,UserLoginForm
from .models import OtpCode,User
from django.contrib.auth import authenticate,login,logout

# Create your views here.

class UserRegisterView(View):
    template_name = 'Accounts/register.html'
    form_class = UserRegisterForm

    def get(self,request):
        form = self.form_class()
        return render(request,self.template_name,{'form':form})

    def post(self,request):
        form = self.form_class(request.POST)
        if form.is_valid():
            random_code = random.randint(1000,9999)
            # send_otp_code(form.cleaned_data['phone_number'],random_code)
            OtpCode.objects.create(phone_number=form.cleaned_data['phone_number'], code=random_code)
            request.session['user_register_info'] = {
                'phone_number': form.cleaned_data['phone_number'],
                'email': form.cleaned_data['email'],
                'full_name': form.cleaned_data['full_name'],
                'password': form.cleaned_data['password'],
            }
            messages.success(request,'OtpCode sent successfully', 'success')
            return redirect('Accounts:verify_code')
        return render(request,self.template_name,{'form':form})


class UserRegisterVerifyCodeView(View):
    form_class = VerifyCodeForm
    template_name = 'Accounts/verify_code.html'

    def get(self,request):
        form = self.form_class()
        return render(request, self.template_name, {'form':form})

    def post(self,request):
        user_session = request.session.get('user_register_info')
        if not user_session:
            return redirect('Accounts:register')
        code_instance = OtpCode.objects.get(phone_number=user_session['phone_number'])
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            if cd['code'] == code_instance.code:
                User.objects.create_user(user_session['phone_number'],user_session['email'],user_session['full_name'],user_session['password'])
                code_instance.delete()
                messages.success(request,'Your register successfully', 'success')
                return redirect('Accounts:register')
            else:
                messages.error(request,'Invalid Code', 'danger')
                return redirect('Accounts:verify_code')
        return render(request,self.template_name,{'form':form})

class UserLoginView(View):
    form_class = UserLoginForm
    template_name = 'Accounts/login.html'

    def get(self,request):
        form = self.form_class
        return render(request,self.template_name,{'form':form})

    def post(self,request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(phone_number=cd['phone_number'],password=cd['password'])
            if user is not None:
                login(request,user)
                if user.phone_number == "09028012727":
                    return redirect('Accounts:special_welcome')
                messages.success(request,'Login successfully', 'success')
                return redirect('Accounts:login')
            messages.error(request,'Invalid Credentials', 'danger')
        return render(request,self.template_name,{'form':form})




class UserLogoutView(LoginRequiredMixin, View):
    def get(self,request):
        logout(request)
        messages.success(request,'Logout successfully', 'success')
        #redirect bayad avz bshe
        return redirect('Accounts:register')




class SpecialWelcomeView(View):

    def get(self, request):
        if not request.user.is_authenticated:
            return redirect('login')

        if request.user.phone_number != "09028012727":
            return redirect('home')

        return render(request, 'Accounts/special_welcome.html')
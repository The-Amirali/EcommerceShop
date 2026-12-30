from django.contrib.auth.views import LoginView
from django.urls import path
from .views import UserRegisterView,UserRegisterVerifyCodeView,UserLogoutView,UserLoginView,SpecialWelcomeView

app_name = 'Accounts'

urlpatterns = [
    path('register/', UserRegisterView.as_view(), name='register'),
    path('verify/', UserRegisterVerifyCodeView.as_view(), name='verify_code'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path(
    'special-welcome/',
        SpecialWelcomeView.as_view(),
        name='special_welcome'),
]
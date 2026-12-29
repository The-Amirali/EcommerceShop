from django.contrib.auth.base_user import AbstractBaseUser
from django.db import models
from .managers import UserManager

# Create your models here.

class User(AbstractBaseUser):
    full_name = models.CharField(max_length = 100)
    email = models.EmailField(max_length = 100, unique = True)
    date_joined = models.DateTimeField(auto_now_add = True)
    last_login = models.DateTimeField(auto_now = True)
    is_admin = models.BooleanField(default = False)
    is_active = models.BooleanField(default = True)
    phone_number = models.CharField(max_length = 11, unique = True)
    thumbnail = models.ImageField(upload_to = 'images/', blank = True, null = True)

    objects = UserManager()
    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = ['email','full_name']

    @property
    def is_staff(self):
        return self.is_admin


    def __str__(self):
        return self.phone_number

    def has_perm(self,perm,obj=None):
        return True

    def has_module_perms(self,app_label):
        return True

class OtpCode(models.Model):
    phone_number = models.CharField(max_length = 11, unique = True)
    code = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f'{self.code}-{self.phone_number}'

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    address = models.CharField(max_length = 100,blank = True, null = True)
    thumbnail = models.ImageField(upload_to = 'images/', blank = True, null = True)
    age = models.PositiveSmallIntegerField(blank = True, null = True)

    def __str__(self):
        return f'Profile of {self.user.phone_number}'
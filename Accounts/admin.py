from django.contrib import admin

from Accounts.models import User, OtpCode, Profile

# Register your models here.

admin.site.register(User)
admin.site.register(OtpCode)
admin.site.register(Profile)
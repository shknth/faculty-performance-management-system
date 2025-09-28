from django.contrib import admin
from .models import signup_details

from .models import User,Profile
# Register your models here.

# user part
class UserAdmin(admin.ModelAdmin):
    list_display=['username','email']
class ProfileAdmin(admin.ModelAdmin):
    list_display=['user','full_name']

admin.site.register(User,UserAdmin)
admin.site.register(Profile,ProfileAdmin)
# user part

admin.site.register(signup_details)
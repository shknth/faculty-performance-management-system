from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.


# signup details is for gathering the information for registration
class signup_details(models.Model):

    DEPARTMENT= [
    ('CSE', 'Computer Science and Engineering'),
    ('EEE', 'Electrical and Electronics Engineering'),
    ('ECE', 'Electrical and Communication Engineering'),
    ('MECH', 'Mechanichal Engineering'),
    ('CIVIL','Civil Engineering'),
    ('IT','Information Technology')
    ]
    
    DESIGNATION=[
        ('EMP','Employee'),
        ('HOD','Head of the Department'),
        ('PRINCIPAL','Principal')
    ]
    

    name=models.CharField(max_length=30,blank=False)
    emp_id=models.CharField(max_length=10,blank=False)
    department=models.CharField(max_length=6, choices=DEPARTMENT, default='CSE')
    designation=models.CharField(max_length=10, choices=DESIGNATION, default='EMP')
    phone_no=models.CharField(max_length=10,blank=False)
    email=models.EmailField(blank=False)
    

    def __str__(self):
        return self.name



# user class is for authnetication purposes

class User(AbstractUser):
    username=models.CharField(max_length=100)
    email=models.EmailField(unique=True)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['username']

    def __str__(self):
        return self.username

class Profile(models.Model):
    user=models.OneToOneField(User,null=True ,on_delete=models.CASCADE)
    full_name=models.CharField(max_length=300)
    
    def __str__(self):
        return self.full_name


def create_user_profile(sender,instance,created,**kwargs):
    if created:
        Profile.objects.create(user=instance)


def save_user_profile(sender,instance,**kwargs):
    instance.profile.save()

post_save.connect(create_user_profile,sender=User)
post_save.connect(save_user_profile,sender=User)
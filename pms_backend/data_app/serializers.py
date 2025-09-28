from rest_framework import serializers
from .models import signup_details

# user profile
from .models import User,Profile
from django.contrib.auth.password_validation import validate_password
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
# user profile


class Signup_Details_Serializer(serializers.ModelSerializer):
    class Meta:
        model=signup_details
        fields= '__all__'



# user profile
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email']

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls,user):
        token=super().get_token(user)

        # token['full_name']=user.profile.full_name
        # token['username']=user.username
        # token['email']=user.email
        # token['emp_id']=user.profile.emp_id
        # token['department']=user.profile.department
        # token['designation']=user.profile.designation
        # token['phone_no']=user.profile.phone_no

        profile = user.profile

        # Add Profile fields to the token
        token['full_name'] = profile.full_name
        token['username']=user.username
        




        return token

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(
        write_only=True,required=True,validators=[validate_password]
    )
    password2=serializers.CharField(
        write_only=True,required=True
    )

    class Meta:
        model=User
        # fields=['email','username','department','designation','phone_no','password','password2']
        fields=['email','username','password','password2']


    def validate(self,attrs):
        if attrs['password']!=attrs['password2']:
            raise serializers.ValidationError(
                {"password":"password fields does not match"}
            )
        return attrs
    def create(self,validated_data):
        user=User.objects.create(
            username=validated_data['username'],
            email=validated_data['email'],
            # emp_id=validated_data['emp_id'],
            # department=validated_data['department'],
            # designation=validated_data['designation'],
            # phone_no=validated_data['phone_no'],

        )
        user.set_password(validated_data['password'])
        user.save()

        return user

# user profile
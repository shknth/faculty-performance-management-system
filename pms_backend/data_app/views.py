from django.shortcuts import render
from .models import signup_details
from .serializers import Signup_Details_Serializer
from rest_framework import viewsets
# Create your views here.

# user profile
from .models import Profile,User
from .serializers import UserSerializer,MyTokenObtainPairSerializer,RegisterSerializer

from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.decorators import api_view,permission_classes
from rest_framework import generics,status
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class=MyTokenObtainPairSerializer

class RegisterView(generics.CreateAPIView):
    queryset=User.objects.all()
    permission_classes=([AllowAny])
    serializer_class=RegisterSerializer

@api_view(['GET','POST'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    if request.method=='GET':
        context=f"hey {request.user} you are seeing GET response ."
        return Response({'response':context},status=status.HTTP_200_OK)

    elif request.method=='POST':
        text=request.POST.get("text")
        response=f"hey {request.user} this is the {text}"
        return Response({'response':response},status=status.HTTP_200_OK)

    return Response({},status=status.HTTP_400_BAD_REQUEST)



# user profile

class Signup_Details_View(viewsets.ModelViewSet):
    queryset=signup_details.objects.all()
    serializer_class=Signup_Details_Serializer




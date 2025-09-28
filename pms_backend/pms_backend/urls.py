from django.contrib import admin
from django.urls import path,include

from data_app.views import Signup_Details_View,RegisterView
from data_app.views import RegisterView

from rest_framework import routers

route=routers.DefaultRouter()
route.register("",Signup_Details_View,basename='sign-up-details')





urlpatterns = [
    path('api/route/', include(route.urls)),
    path('api/data/', include('data_app.urls')),
    path('admin/', admin.site.urls),
]

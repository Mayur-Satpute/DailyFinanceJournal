from django.urls import path
from . import views as v

urlpatterns = [
    path('register', v.register, name='register'),
    path('login', v.Signin, name='login'),
    path('logout', v.Signout, name='logout'),
]
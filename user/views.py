from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import make_password
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q
from django.views.generic.base import View
from utils.email_send import send_email
# Create your views here.

from .models import UserProfile
from .forms import LoginForm,RegisterForm


class CustomBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            user = UserProfile.objects.get(
                Q(username=username) | Q(email=username))
            if user.check_password(password):
                return user
        except Exception as e:
            return e

class LoginView(View):
    def get(self, request):
        return render(request, "login.html", context={})
    def post(self, request):
        login_form=LoginForm(request.POST)
        if login_form.is_valid():
            user_name = request.POST.get("username", "")
            pass_word = request.POST.get("password", "")
            user = authenticate(username=user_name, password=pass_word)
            if user is not None:     
                login(request, user)
                return render(request, 'index.html',context={"user":user})
            else:
                return render(request, 'login.html', context={"msg": "密码错误"})
        else:
            return render(request, 'login.html', context={"login_form": login_form})

class RegisterView(View):
    def get(self,request):
        register_form=RegisterForm()
        return render(request,'register.html',context={"register_form":register_form})
    def post(self,request):
        registe_form=RegisterForm(request.POST)
        if registe_form.is_valid():
            user_name = request.POST.get("email", "")
            pass_word = request.POST.get("password", "")
            user = UserProfile()
            user.username=user_name
            user.email=user_name
            user.password=make_password(pass_word)
            user.save()
            send_email(user_name,type="register")
            print("发送成功")
            return render(request,'login.html')
        else:
            return render(request,'register.html',context={"register_form":registe_form})
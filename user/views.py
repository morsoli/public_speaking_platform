from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import make_password
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q
from django.views.generic.base import View
from utils.email_send import send_email
from utils.mixin_utils import LoginRequiredMixin
# Create your views here.

from django.http import HttpResponse

from .models import UserProfile,EmailVerify
from .forms import LoginForm,RegisterForm,ForgetForm,ModifyForm,UploadImageForm

#自定义后台认证（添加邮箱认证）
class CustomBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            user = UserProfile.objects.get(
                Q(username=username) | Q(email=username))
            if user.check_password(password):
                return user
        except Exception as e:
            return e

#点击链接激活功能
class ActivateView(View):
    def get(self,request,active_code):
        all_records=EmailVerify.objects.filter(verifycode=active_code)
        if all_records:
            for record in all_records:
                email=record.email
                user=UserProfile.objects.get(email=email)
                user.is_active=True
                user.save()
        #链接失效
        else:
            return render(request,"active_fail.html")
        return render(request,"login.html")

#登录功能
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
                if user.is_active:
                    login(request, user)
                    return render(request, 'index.html')
                else:
                    return render(request, 'login.html', context={"msg": "用户未激活"})
            else:
                return render(request, 'login.html', context={"msg": "密码错误"})
        else:
            return render(request, 'login.html', context={"login_form": login_form})


#注册功能
class RegisterView(View):
    def get(self,request):
        register_form=RegisterForm()
        return render(request,'register.html',context={"register_form":register_form})
    def post(self,request):
        registe_form=RegisterForm(request.POST)
        if registe_form.is_valid():
            user_name = request.POST.get("email", "")
            #对账号进行验证
            if UserProfile.objects.filter(email=user_name):
                return render(request,"register.html",context={"msg":"用户已存在","register_form":registe_form})
            pass_word = request.POST.get("password", "")
            user = UserProfile() 
            user.username=user_name
            user.email=user_name
            user.password=make_password(pass_word)
            user.is_active=False
            user.save()
            send_email(user_name,type="register")
            print("发送成功")
            return render(request,'login.html')
        else:
            return render(request,'register.html',context={"register_form":registe_form})


#忘记密码功能
class ForgetView(View):
    def get(self,request):
        forget_form=ForgetForm()
        return render(request,"forgetpwd.html",context={"forget_form":forget_form})
    def post(self,request):
        forget_form=ForgetForm(request.POST)
        if forget_form.is_valid():
            email=request.POST.get("email","")
            send_email(email,type="forget")
            return render(request,"send_success.html")
        else:
            return render(request,"forgetpwd.html",{"forget_form":forget_form})


#点击链接重置功能
class ResetPasswordView(View):
    def get(self,request,reset_code):
        all_records=EmailVerify.objects.filter(verifycode=reset_code)
        if all_records:
            for record in all_records:
                email=record.email
                return render(request,"password_reset.html",context={"email":email})
        else:
            return render(request,"active_fail.html")
        return render(request,"login.html")


#更改功能实现
class ModifyView(View):
    def post(self,request):
        modify_form=ModifyForm(request.POST)
        if modify_form.is_valid():
            password1=request.POST.get("password1","")
            password2=request.POST.get("password2","")
            email=request.POST.get("email","")
            if password1!=password2:
                return render(request,"password_reset.html",{"email":email,"msg":"密码不一致"})
            user=UserProfile.objects.get(email=email)
            user.password=make_password(password2)
            user.save()
            return render(request,"login.html")
        else:
            email=request.POST.get("email","")
            return render(request,"password_reset.html",{"email":email,"modify_form":modify_form})

class UserInfoView(LoginRequiredMixin,View):
    def get(self,request):
        context={}
        return render(request,"usercenter-info.html",context=context)
# 头像上传功能
class UploadImageView(LoginRequiredMixin,View):
    def post(self,request):
        image_form=UploadImageForm(request.POST,request.FILES,instance=request.user)
        if image_form.is_valid():
            image_form.save()
            return HttpResponse("{'status':'success'}",content_type='application/json')
        else:
            return HttpResponse("{'status':'fail'}",content_type='application/json')
from django.shortcuts import render, redirect
from django.shortcuts import render_to_response
from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import make_password
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import logout
from django.db.models import Q
from django.views.generic.base import View
from utils.email_send import send_email
from utils.mixin_utils import LoginRequiredMixin
# Create your views here.

from django.http import HttpResponse,HttpResponseRedirect,Http404
from django.urls import reverse

from .models import UserProfile,EmailVerify
from .forms import LoginForm,RegisterForm,ForgetForm,ModifyForm,UploadImageForm,UserInfoForm
from operation.models import Collect
from speech.models import Speech
from school.models import School,Teacher
from operation.models import Message
from pure_pagination import Paginator
import json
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


#更改密码功能实现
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
        return render(request,"usercenter-info.html")
    def post(self,request):
        user_info_form=UserInfoForm(request.POST,instance=request.user)
        if user_info_form.is_valid():
            user_info_form.save()
            return HttpResponse('{"status":"success"}', content_type='application/json')
        else:
            return HttpResponse(json.dumps(user_info_form.errors), content_type='application/json')

# 头像上传功能
class UploadImageView(LoginRequiredMixin,View):
    def post(self,request):
        image_form=UploadImageForm(request.POST,request.FILES,instance=request.user)
        if image_form.is_valid():
            image_form.save()
            return HttpResponse('{"status":"success"}',content_type="application/json")
        else:
            return HttpResponse('{"status":"fail"}',content_type="application/json")

# 退出登录实现
class LogoutView(View):
      def get(self,request):
          logout(request)
          return HttpResponseRedirect(reverse('index'))

# 修改密码功能
class UpdatePasswordView(View):
    def post(self,request):
        modify_form=ModifyForm(request.POST)
        if modify_form.is_valid():
            password1=request.POST.get("password1","")
            password2=request.POST.get("password2","")
            if password1!=password2:
                return HttpResponse('{"status":"fail","msg":"密码不一致"}',content_type="application/json")
            user=request.user           
            user.password=make_password(password2)
            user.save()
            return HttpResponse('{"status":"success","msg":"修改成功"}',content_type="application/json")
        else:
            return HttpResponse(json.dumps(modify_form.errors),content_type="application/json")

# 发送修改邮箱验证码
class SendEmailCodeView(LoginRequiredMixin,View):
    def get(self,request):
        email=request.GET.get("email","")
        if UserProfile.objects.filter(email=email):
            return HttpResponse('{"email":"邮箱已存在"}',content_type="application/json")
        send_email(email,type="updateemail")
        return HttpResponse('{"status":"success"}',content_type="application/json")

# 更新邮箱
class UpdateEmailView(LoginRequiredMixin, View):
    def post(self, request):
        email = request.POST.get("email", "")
        code = request.POST.get("verifycode", "")
        existed_records = EmailVerify.objects.filter(email=email, verifycode=code, send_type='updateemail')
        if existed_records:
            user = request.user
            user.email = email
            user.save()
            return HttpResponse('{"status":"success"}', content_type='application/json')
        else:
            return HttpResponse('{"email":"验证码无效"}', content_type='application/json')

class CollectSpeechView(LoginRequiredMixin,View):
    def get(self,request):
        speeches=[]
        fav_speeches=Collect.objects.filter(user=request.user,collect_type=1)  
        choice="colect"
        if fav_speeches:     
            for fav_speech in fav_speeches:
                speeches.append(Speech.objects.get(id=fav_speech.collect_id))
            context={
            "speeches":speeches,
            "choice:":choice
        }
        else:
            context={"choice:":choice}
        return render(request,"usercenter-fav-course.html",context=context)

class CollectSchoolView(LoginRequiredMixin,View):
    def get(self,request):
        schools=[]
        fav_schools=Collect.objects.filter(user=request.user,collect_type=2)  
        choice="colect"
        if fav_schools:     
            for fav_school in fav_schools:
                schools.append(School.objects.get(id=fav_school.collect_id))
            context={
            "schools":schools,
            "choice:":choice
        }
        else:
            context={ "choice:":choice}
        return render(request,"usercenter-fav-org.html",context=context)

class CollectTeacherView(LoginRequiredMixin,View):
    def get(self,request):
        teachers=[]
        fav_teachers=Collect.objects.filter(user=request.user,collect_type=3)
        choice="collect"
        if fav_teachers:
            for fav_teacher in fav_teachers:
                teachers.append(Teacher.objects.get(id=fav_teacher.collect_id))
            context={
                "teachers":teachers,
                "choice":choice
            }
        else:
            context={"choice":choice}
        return render(request,"usercenter-fav-teacher.html",context=context)

class MessageView(LoginRequiredMixin,View):
    def get(self,request):
        messages=Message.objects.filter(user=request.user)
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1
        p = Paginator(messages, 1,request=request)
        messages = p.page(page)
        print(messages.object_list)
        context={
        "messages":messages
        }
        return render(request, "usercenter-message.html", context=context)

def page_not_found(request,exception):
    response=render_to_response("404.html",{})
    response.status_code=404
    return response
def page_error(request):
    response=render_to_response("500.html",{})
    response.status_code=500
    return response

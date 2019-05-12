"""mysite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include,re_path
from django.views.static import serve
from django.views.generic import TemplateView
import xadmin
from .settings import MEDIA_ROOT

from user.views import LoginView,RegisterView,ForgetView
from user.views import ActivateView,ResetPasswordView,ModifyView

from school.views import SchoolListView,TearchListView

from speech.views import SpeechListView

urlpatterns = [
    path('school/', include('school.urls')),
    path('xadmin/', xadmin.site.urls),
    path('',TemplateView.as_view(template_name='index.html'),name="index"),
    path('login/',LoginView.as_view(),name="login"),
    path('register',RegisterView.as_view(),name="register"),
    path('captcha/',include('captcha.urls')),
    path('active/<str:active_code>/',ActivateView.as_view(),name="activeuser"),
    path('forget/',ForgetView.as_view(),name="forgetpwd"),
    path('reset/<str:reset_code>/',ResetPasswordView.as_view(),name="reset_pwd"),
    path('modify/',ModifyView.as_view(),name="modify_pwd"),
    path('school_list/',SchoolListView.as_view(),name="school_list"),
    path('teacher_list/',TearchListView.as_view(),name="teacher_list"),
    path('speech_list/',SpeechListView.as_view(),name="speech_list"),
    re_path('media/(?P<path>.*)',serve,{"document_root":MEDIA_ROOT})
]

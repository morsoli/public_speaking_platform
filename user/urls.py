from django.urls import path

from .views import UserInfoView, UploadImageView, UpdatePasswordView, LogoutView, SendEmailCodeView, UpdateEmailView, CollectSpeechView, CollectSchoolView, CollectTeacherView,MessageView
app_name = "user"

urlpatterns = [
    path('info/', UserInfoView.as_view(), name="info"),
    path('logout/', LogoutView.as_view(), name="logout"),
    path('img/upload/', UploadImageView.as_view(), name="img_upload"),
    path('update/pwd/', UpdatePasswordView.as_view(), name="pwd_update"),
    path('sendemail_code/', SendEmailCodeView.as_view(),
         name="sendemail_code"),
    path("update_email/", UpdateEmailView.as_view(), name='update_email'),
    path("collect/speech/", CollectSpeechView.as_view(),
         name="collect_speech"),
    path("collect/school/", CollectSchoolView.as_view(),
         name="collect_school"),
    path("collect/teacher/",
         CollectTeacherView.as_view(),
         name="collect_teacher"),
    path("message/",MessageView.as_view(),name="message" )
]
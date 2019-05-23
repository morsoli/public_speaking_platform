from django.urls import path

from .views import UserInfoView,UploadImageView
app_name="user"

urlpatterns=[
    path('info/',UserInfoView.as_view(),name="info"),
    path('img/upload/',UploadImageView.as_view(), name="img_upload")
]
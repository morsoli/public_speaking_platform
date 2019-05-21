from django.urls import path
from .views import (SchoolHomeView, SchoolSpeechView, SchoolDescriptionView, 
SchoolTeacherView, CollectView, SchoolListView, TearchListView,TeacherView)
app_name = 'school'
urlpatterns = [
    path('school_list/', SchoolListView.as_view(), name="school_list"),
    path('teacher_list/', TearchListView.as_view(), name="teacher_list"),
    path('<int:teacher_id>/teacher/',TeacherView.as_view(),name='teacher_detail'),
    path('<int:school_id>/home/', SchoolHomeView.as_view(), name='home'),
    path('<int:school_id>/speech/', SchoolSpeechView.as_view(), name='speech'),
    path('<int:school_id>/description/',
         SchoolDescriptionView.as_view(),
         name='description'),
    path('<int:school_id>/teacher/',
         SchoolTeacherView.as_view(),
         name='teacher'),
    path('add_fav/', CollectView.as_view(), name='add_fav'),
]
from django.urls import path
from .views import SchoolHomeView,SchoolSpeechView,SchoolDescriptionView,SchoolTeacherView,CollectView
app_name = 'school'
urlpatterns=[
    path('<int:school_id>/home/',SchoolHomeView.as_view(),name='home'),
    path('<int:school_id>/speech/',SchoolSpeechView.as_view(),name='speech'),
    path('<int:school_id>/description/',SchoolDescriptionView.as_view(),name='description'),
    path('<int:school_id>/teacher/',SchoolTeacherView.as_view(),name='teacher'),
    path('add_fav/',CollectView.as_view(),name='add_fav'),
]
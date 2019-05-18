from django.urls import path
from .views import SpeechListView,SpeechDetailView
app_name = 'speech'
urlpatterns=[
    path('speech_list/',SpeechListView.as_view(),name="speech_list"),
    path('<int:speech_id>/detail/',SpeechDetailView.as_view(),name="speech_detail")
]
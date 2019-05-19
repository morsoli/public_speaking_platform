from django.urls import path
from .views import SpeechListView,SpeechDetailView,AddCommentView,DisplayView
app_name = 'speech'
urlpatterns=[
    path('speech_list/',SpeechListView.as_view(),name="speech_list"),
    path('<int:speech_id>/detail/',SpeechDetailView.as_view(),name="speech_detail"),
    path('add-comment/',AddCommentView.as_view(),name="add_comment"),
    path('<int:speech_id>/display/',DisplayView.as_view(),name="display")
]
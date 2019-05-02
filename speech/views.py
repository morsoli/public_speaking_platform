from django.shortcuts import render
from django.views.generic import View
# Create your views here.

class SpeechListView(View):
    def get(self,request):
        return render(request,'course-list.html',context={})

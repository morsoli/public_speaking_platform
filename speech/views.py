from django.shortcuts import render
from django.views.generic import View
from pure_pagination import PageNotAnInteger,Paginator,EmptyPage
# Create your views here.

from .models import Speech

class SpeechListView(View):
    def get(self,request):
        speech_list=Speech.objects.all().order_by("-add_time")

        hot_speechs=speech_list.order_by("-click")[:2]

        sort = request.GET.get('sort','')
        if sort:
            # 按参与人数
            if sort=="view":
                speech_list=speech_list.order_by('-view')
            # 按热度
            elif sort=="click":
                speech_list=speech_list.order_by('-click')

        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1
        # Provide Paginator with the request object for complete querystring generation
        p = Paginator(speech_list, 3,request=request)
        speech_list = p.page(page)
        context={
            'speech_list': speech_list,
            'sort':sort,
            'hot_speechs':hot_speechs
        }
        return render(request,'course-list.html',context=context)
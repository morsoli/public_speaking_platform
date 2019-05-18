from django.shortcuts import render
from django.views.generic import View
from pure_pagination import PageNotAnInteger,Paginator,EmptyPage
# Create your views here.

from .models import Speech
from operation.models import Collect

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
            'hot_speechs':hot_speechs,
            'choice':'speech'
        }
        return render(request,'course-list.html',context=context)

class SpeechDetailView(View):
    def get(self,request,speech_id):
        query_speech=Speech.objects.get(id=int(speech_id))
        query_speech.click+=1
        query_speech.save()        
        #是否收藏演讲
        has_fav_course = False
        #是否收藏学校
        has_fav_org = False
        if request.user.is_authenticated:
            if Collect.objects.filter(user=request.user, collect_id=query_speech.id, collect_type=1):
                has_fav_course=True
            if Collect.objects.filter(user=request.user, collect_id=query_speech.school.id, collect_type=2):
                has_fav_org = True
        context={
            'query_speech':query_speech,
            'has_fav_course':has_fav_course,
            'has_fav_org':has_fav_org,
        }
        return render(request,'course-detail.html',context=context)
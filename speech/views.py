from django.shortcuts import render
from django.views.generic import View
from pure_pagination import PageNotAnInteger,Paginator,EmptyPage
from django.db.models import Q
# Create your views here.

from django.http import HttpResponse

from .models import Speech,Source
from operation.models import Collect,SpeechComment
from utils.mixin_utils import LoginRequiredMixin

class SpeechListView(View):
    def get(self,request):
        speech_list=Speech.objects.all().order_by("-add_time")
        hot_speechs=speech_list.order_by("-click")[:2]
        search_word=request.GET.get("keywords","")
        if search_word:
            speech_list=Speech.objects.filter(Q(name__icontains=search_word)|Q(description__icontains=search_word)|Q(detail__icontains=search_word))
            print(speech_list)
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

        # 评论和资源
        comments = SpeechComment.objects.filter(speech=query_speech).order_by('-add_time')[:3]
        sources = Source.objects.filter(speech=query_speech)
        context={
            'query_speech':query_speech,
            'has_fav_course':has_fav_course,
            'has_fav_org':has_fav_org,
            'comments':comments,
            'sources':sources
        }
        return render(request,'course-detail.html',context=context)

class AddCommentView(LoginRequiredMixin,View):
    def post(self,request):
        if not request.user.is_authenticated:
            return HttpResponse('{"status":"fail","msg":"用户未登录"}',content_type="application/json")
        speech_id=request.POST.get('speech_id',0)
        speech_id=int(speech_id)
        comment=request.POST.get('comments','')
        print(speech_id,comment)
        if speech_id>0 and comment:
            comment_speech=Speech.objects.get(id=speech_id)
            add_comment=SpeechComment()
            add_comment.user=request.user
            add_comment.content=comment
            add_comment.speech=comment_speech
            add_comment.save()
            return HttpResponse('{"status":"success","msg":"评论成功"}',content_type="application/json")
        else:
            return HttpResponse('{"status":"fail","msg":"评论失败"}',content_type='application/json')

class DisplayView(View):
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

        # 评论和资源
        comments = SpeechComment.objects.filter(speech=query_speech).order_by('-add_time')[:3]
        sources = Source.objects.filter(speech=query_speech)
        context={
            'query_speech':query_speech,
            'has_fav_org':has_fav_org,
            'comments':comments,
            'sources':sources
        }
        return render(request,'course-play.html',context=context)
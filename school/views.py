from django.shortcuts import render
from django.views.generic import View
# Create your views here.
from pure_pagination import PageNotAnInteger,Paginator,EmptyPage

from django.http import HttpResponse
from django.db.models import Q

from .models import School,Teacher
from speech.models import Speech
from operation.models import Collect

class SchoolListView(View):
    def get(self,request):
        schools = School.objects.all()
        citys = School.objects.values("city").distinct()
        city_name = request.GET.get('city','')
        search_word=request.GET.get("keywords","")
        if search_word:
            schools=School.objects.filter(Q(name__icontains=search_word)|Q(description__icontains=search_word))
            print(schools)
        hot_schools = schools.order_by("-click")[:3]
        if city_name:
            schools=schools.filter(city=city_name)
        sort = request.GET.get('sort','')
        if sort:
            if sort=="student":
                schools=schools.order_by('-student_num')
            elif sort=="course":
                schools=schools.order_by('-speech_num')
        city_list=[]
        for city in citys:
            city_list.append(city["city"])
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1
        # Provide Paginator with the request object for complete querystring generation
        p = Paginator(schools, 2,request=request)
        school_list = p.page(page)
        school_num = schools.count()
        context={
            "school_list":school_list,
            "city_list":city_list,
            "school_num":school_num,
            'city_name':city_name,
            'hot_schools':hot_schools,
            'sort':sort,
            'choice':'school'
        }
        return render(request,'org-list.html',context=context)

class SchoolHomeView(View):
    def get(self,request,school_id):
        current_page='home'
        query_school=School.objects.get(id=int(school_id))
        is_collected=False
        if request.user.is_authenticated:
            if Collect.objects.filter(user=request.user, collect_id=query_school.id, collect_type=2):
                is_collected = True

        # 外键反查询
        all_speech = query_school.speech_set.all()[:3]
        all_teacher = query_school.teacher_set.all()
        context={
            'all_speech':all_speech,
            'all_teacher':all_teacher,
            'query_school':query_school,
            'current_page':current_page,
            'is_collected':is_collected,
        }
        return render(request,'org-detail-homepage.html',context=context)

class SchoolSpeechView(View):
    def get(self,request,school_id):
        current_page='speech'
        query_school=School.objects.get(id=int(school_id))
        is_collected=False
        if request.user.is_authenticated:
            if Collect.objects.filter(user=request.user, collect_id=query_school.id, collect_type=2):
                is_collected = True
        # 外键反查询
        all_speech = query_school.speech_set.all()
        context={
            'all_speech':all_speech,
            'query_school':query_school,
            'current_page':current_page,
            'is_collected':is_collected,
        }
        return render(request,'org-detail-course.html',context=context)

class SchoolDescriptionView(View):
    def get(self,request,school_id):
        current_page='description'
        query_school=School.objects.get(id=int(school_id))
        is_collected=False
        if request.user.is_authenticated:
            if Collect.objects.filter(user=request.user, collect_id=query_school.id, collect_type=2):
                is_collected = True
        # 外键反查询
        context={
            'query_school':query_school,
            'current_page':current_page,
            'is_collected':is_collected,
        }
        return render(request,'org-detail-desc.html',context=context)

class SchoolTeacherView(View):
    def get(self,request,school_id):
        current_page='teacher'
        query_school=School.objects.get(id=int(school_id))
        is_collected=False
        if request.user.is_authenticated:
            if Collect.objects.filter(user=request.user, collect_id=query_school.id, collect_type=2):
                is_collected = True
        # 外键反查询
        all_teacher = query_school.teacher_set.all()
        context={
            'all_teacher':all_teacher,
            'query_school':query_school,
            'current_page':current_page,
            'is_collected':is_collected,
        }
        return render(request,'org-detail-teachers.html',context=context)

class CollectView(View):
    def post(self,request):
        collect_type = request.POST.get('collect_type')
        collect_id = request.POST.get('collect_id')
        collect_type=int(collect_type)
        collect_id=int(collect_id)
        if not request.user.is_authenticated:
            #判断用户登录状态
            return HttpResponse("{'status':'fail','msg':'用户未登录'}",content_type='application/json')
        exist_record=Collect.objects.filter(user=request.user,collect_id=collect_id,collect_type=collect_type)
        if exist_record:
            exist_record.delete()
            if collect_type==1:
                speech = Speech.objects.get(id=collect_id)
                speech.collection-=1
                if speech.collection<0:
                    speech.collection=0
                speech.save()
            elif collect_type==2:
                school =School.objects.get(id=collect_id)
                school.collection-=1
                if school.collection<0:
                    school.collection=0
                school.save()
            elif collect_type==3:
                teacher =Teacher.objects.get(id=collect_id)
                teacher.collection-=1
                if teacher.collection<0:
                    teacher.collection=0
                teacher.save()
            return HttpResponse('{"status":"success", "msg":"收藏"}', content_type='application/json')
        else:
            user_fav = Collect()
            if collect_id > 0 and collect_type > 0:
                user_fav.user = request.user
                user_fav.collect_id = collect_id
                user_fav.collect_type = collect_type
                user_fav.save()
                if collect_type==1:
                    speech = Speech.objects.get(id=collect_id)
                    speech.collection+=1
                    speech.save()
                elif collect_type==2:
                    school =School.objects.get(id=collect_id)
                    school.collection+=1
                    school.save()
                elif collect_type==3:
                    teacher =Teacher.objects.get(id=collect_id)
                    teacher.collection+=1
                    teacher.save()
                return HttpResponse('{"status":"success", "msg":"已收藏"}', content_type='application/json')
            else:
                return HttpResponse("{'status':'fail','msg':'收藏失败'}",content_type='application/json')   

class TearchListView(View):
    def get(self,request):
        sort=request.GET.get("sort","")
        search_word=request.GET.get("keywords","")
        teachers=Teacher.objects.all()
        if search_word:
            teachers=Teacher.objects.filter(Q(name__icontains=search_word)|Q(description__icontains=search_word))
            print(teachers)
        if sort=="hot":
            teachers=Teacher.objects.all().order_by("-collection")
        try:
            page = request.GET.get('page', 1)
        except PageNotAnInteger:
            page = 1
        p=Paginator(teachers,2,request=request)
        teacher_list=p.page(page)
        choice ='teacher'
        counts=teachers.count()
        context={
            "choice":choice,
            "counts":counts,
            "sort":sort,
            "teacher_list":teacher_list
        }
        return render(request,"teachers-list.html",context=context)

class TeacherView(View):
    def get(self,request,teacher_id):
        teacher_id=int(teacher_id)
        teacher=Teacher.objects.get(id=teacher_id)
        speeches = Speech.objects.filter(teacher=teacher)
        has_teacher_faved = False
        has_org_faved = False
        if request.user.is_authenticated:
            if Collect.objects.filter(user=request.user, collect_type=3, collect_id=teacher_id):
                has_teacher_faved = True
        context={
            "teacher":teacher,
            "speeches":speeches,
            "has_teacher_faved":has_teacher_faved
        }     
        return render(request,"teacher-detail.html",context=context)
from django.shortcuts import render
from django.views.generic import View
# Create your views here.
from pure_pagination import PageNotAnInteger,Paginator,EmptyPage

from .models import School

class SchoolListView(View):

    def get(self,request):
        schools = School.objects.all()
        citys = School.objects.values("city").distinct()
        school_num = School.objects.count()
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
        context={
            "school_list":school_list,
            "city_list":city_list,
            "school_num":school_num
        }
        return render(request,'org-list.html',context=context)


class TearchListView(View):
    def get(self,request):
        return render(request,'teachers-list.html',context={})

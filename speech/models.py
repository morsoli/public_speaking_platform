from django.db import models
from datetime import datetime
from school.models import School,Teacher
# Create your models here.

class Speech(models.Model):
    name = models.CharField(max_length=80,verbose_name="演讲题目")
    description = models.CharField(max_length=100,verbose_name="简短描述")
    detail = models.CharField(max_length =255,verbose_name="详细信息显示")
    time=models.IntegerField(default=0,verbose_name="时长(分钟)")
    view=models.IntegerField(default=0,verbose_name="观看人数")
    collection= models.IntegerField(default=0,verbose_name="收藏人数")
    image = models.ImageField(max_length=100,upload_to="course/%Y/%m",verbose_name="封面图片")
    click = models.IntegerField(default=0,verbose_name="点击人数")
    add_time = models.DateTimeField(default=datetime.now,verbose_name="上传时间")
    school = models.ForeignKey(School,on_delete=models.CASCADE,verbose_name="所属学校",null=True,blank=True)
    teacher= models.ForeignKey(Teacher,on_delete=models.CASCADE,verbose_name="所属老师",null=True)
    def get_school(self):
        return self.school.name
    def __str__(self):
        return self.name
    class Meta:
        verbose_name="演讲信息"
        verbose_name_plural=verbose_name
        
class Source(models.Model):
    speech = models.ForeignKey(Speech,verbose_name="所属演讲",on_delete=models.CASCADE)
    name = models.CharField(max_length=80,verbose_name="资源名称")
    dowload = models.FileField(max_length=100,upload_to="speech/source/%Y/%m",verbose_name="资源文件")
    upload_time = models.DateTimeField(default=datetime.now)
    def __str__(self):
        return self.name
    class Meta:
        verbose_name="下载资源"
        verbose_name_plural=verbose_name




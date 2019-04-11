from django.db import models
from datetime import datetime
# Create your models here.
class School(models.Model):
    name = models.CharField(max_length=80,verbose_name="学校名称")
    description = models.CharField(max_length=255,verbose_name="介绍")
    collection = models.IntegerField(default=0)
    click=models.IntegerField(default=0)
    image=models.ImageField(upload_to="school/%Y/%m",max_length=100,verbose_name="封面图")
    city = models.CharField(max_length=80,verbose_name="城市")
    add_time = models.DateTimeField(default=datetime.now)

class Teacher(models.Model):
    name = models.CharField(max_length=20)
    status = models.CharField(max_length=80,verbose_name="身份")
    description = models.CharField(max_length=100)
    school = models.ForeignKey(School,on_delete=models.CASCADE,verbose_name="所属学校")
    avatar = models.ImageField(upload_to="teacher/%Y/%m",max_length=100,verbose_name="头像")
    collection = models.IntegerField(default=0)
    add_time=models.DateTimeField(default=datetime.now)
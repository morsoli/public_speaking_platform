from django.db import models
from datetime import datetime
# Create your models here.
class School(models.Model):
    name = models.CharField(max_length=80,verbose_name="学校名称")
    description = models.CharField(max_length=255,verbose_name="介绍")
    collection = models.IntegerField(default=0,verbose_name="收藏")
    click=models.IntegerField(default=0,verbose_name="点击人数")
    image=models.ImageField(upload_to="school/%Y/%m",max_length=100,verbose_name="封面图")
    city = models.CharField(max_length=80,verbose_name="城市")
    add_time = models.DateTimeField(default=datetime.now,verbose_name="添加时间")
    student_num = models.IntegerField(default=0,verbose_name="学习人数")
    speech_num = models.IntegerField(default=0,verbose_name="演讲数")
    def __str__(self):
        return self.name
    
    def get_teacher_num(self):
        # 反查询老师数量
        return self.teacher_set.all().count()

    class Meta:
        verbose_name="学校机构"
        verbose_name_plural=verbose_name
class Teacher(models.Model):
    name = models.CharField(max_length=20,verbose_name="姓名")
    status = models.CharField(max_length=80,verbose_name="身份")
    description = models.CharField(max_length=100)
    school = models.ForeignKey(School,on_delete=models.CASCADE,verbose_name="所属学校")
    avatar = models.ImageField(upload_to="teacher/%Y/%m",max_length=100,verbose_name="头像")
    collection = models.IntegerField(default=0,verbose_name="收藏人数")
    add_time=models.DateTimeField(default=datetime.now)
    def __str__(self):
        return self.name
    def get_school(self):
        return self.school.name
    class Meta:
        verbose_name="老师"
        verbose_name_plural=verbose_name
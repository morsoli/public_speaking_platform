from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
from datetime import datetime
class  UserProfile(AbstractUser):
    nickname = models.CharField(max_length=125,verbose_name="昵称",default="")
    birthday = models.DateField(null = True,blank=True,verbose_name="生日")
    gender = models.CharField(max_length=8,choices=(("female","女"),("male","男")),default="保密")
    email =models.EmailField(max_length=25,default="")
    address = models.CharField(max_length=125,default="")
    phonenum = models.CharField(max_length=11,blank=True,null=True)
    avatar = models.ImageField(max_length=100, upload_to="image/%Y/%m",default="image/default.png") 
    class Meta:
        verbose_name="用户信息"
        verbose_name_plural=verbose_name
class EmailVerify(models.Model):
    verifycode = models.CharField(max_length=6,verbose_name="验证码")
    email = models.EmailField(max_length=25,verbose_name="邮箱")
    send_type = models.CharField(max_length=25,choices=(("register","注册"),("forget","找回密码"),("updateemail","修改邮箱")),verbose_name="发送类型")
    send_time = models.DateTimeField(default=datetime.now,verbose_name="发送时间")
    class Meta:
        verbose_name="邮箱验证"
        verbose_name_plural = verbose_name
    def __str__(self):
        return "{0}{1}".format(self.verifycode,self.email)
class Banner(models.Model):
    title=models.CharField(max_length=100,verbose_name="图片标题")
    url = models.URLField(max_length=225,verbose_name="访问地址")
    image = models.ImageField(max_length=100,upload_to="banner/%Y/%m",default="banner/default.png")
    order = models.IntegerField(default=100,verbose_name="轮播顺序") #defalut可以传函数，实现任意播放顺序
    add_time = models.DateTimeField(default=datetime.now,verbose_name="添加时间")

    class Meta:
        verbose_name="轮播图"
        verbose_name_plural=verbose_name


    
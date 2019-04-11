from django.db import models
from datetime import datetime
# Create your models here.
from user.models import UserProfile
from speech.models import Speech
from school.models import School,Teacher

class SpeechComment(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name="评论的用户")
    speech = models.ForeignKey(Speech,on_delete=models.CASCADE,verbose_name="评论的演讲")
    content = models.CharField(max_length=255)
    add_time = models.DateTimeField(default=datetime.now,verbose_name="评论时间")

class Collect(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name="收藏的用户")
    collect_id = models.IntegerField(default=0, verbose_name="数据id")
    collect_type = models.IntegerField(choices=((1,"演讲"),(2,"学校"),(3,"老师")), default=1, verbose_name="收藏类型")
    add_time = models.DateTimeField(default=datetime.now,verbose_name="收藏时间")

class Message(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    content = models.TextField(verbose_name="消息内容")
    recieve_time = models.DateTimeField(default = datetime.now)
    is_read = models.BooleanField(default=False,verbose_name="是否已读")

class Watched(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    speech = models.ForeignKey(Speech,on_delete=models.CASCADE)
    watch_time = models.DateTimeField(default = datetime.now)

    class Meta:
        verbose_name="看过的演讲"

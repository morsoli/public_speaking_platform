from django.db import models
from datetime import datetime
# Create your models here.
from user.models import UserProfile
from speech.models import Speech
from school.models import School,Teacher

class SpeechComment(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name="评论的用户")
    speech = models.ForeignKey(Speech,on_delete=models.CASCADE,verbose_name="评论的演讲")
    content = models.CharField(max_length=255,verbose_name="评论内容")
    add_time = models.DateTimeField(default=datetime.now,verbose_name="评论时间")
    def __str__(self):
        return self.user.__str__
    class Meta:
        verbose_name="评论功能"
        verbose_name_plural=verbose_name
class Collect(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name="收藏的用户")
    collect_id = models.IntegerField(default=0, verbose_name="数据id")
    collect_type = models.IntegerField(choices=((1,"演讲"),(2,"学校"),(3,"老师")), default=1, verbose_name="收藏类型")
    add_time = models.DateTimeField(default=datetime.now,verbose_name="收藏时间")
    def __str__(self):
        return self.user.__str__()
    class Meta:
        verbose_name="收藏功能"
        verbose_name_plural=verbose_name
class Message(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name="接受用户")
    content = models.TextField(verbose_name="消息内容")
    recieve_time = models.DateTimeField(default = datetime.now,verbose_name="接收时间")
    is_read = models.BooleanField(default=False,verbose_name="是否已读")
    def __str__(self):
        return self.user.__str__()
    class Meta:
        verbose_name="通知功能"
        verbose_name_plural=verbose_name
class Watched(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name="用户")
    speech = models.ForeignKey(Speech,on_delete=models.CASCADE,verbose_name="演讲")
    watch_time = models.DateTimeField(default = datetime.now,verbose_name="观看时间")
    def __str__(self):
        return self.user.__str__()
    class Meta:
        verbose_name="看过的演讲"
        verbose_name_plural=verbose_name

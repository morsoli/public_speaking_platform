from operation.models import SpeechComment,Collect,Message,Watched
import xadmin
class SpeechCommentAdmin(object):
    list_display=["user","speech","content","add_time"]
    search_field=["user","speech","content","add_time"]
    list_filter=["user","speech","content","add_time"]
class CollectAdmin(object):
    list_display=["user","collect_id","collect_type","add_time"]
    search_field=["user","collect_id","collect_type","add_time"]
    list_filter=["user","collect_id","collect_type","add_time"]
class MessageAdmin(object):
    list_display=["user","is_read","content","recieve_time"]
    search_field=["user","is_read","content","recieve_time"]
    list_filter=["user","is_read","content","recieve_time"]
class WatchedAdmin(object):
    list_display=["user","speech","watch_time"]
    search_field=["user","speech","watch_time"]
    list_filter=["user","speech","watch_time"]

xadmin.site.register(SpeechComment,SpeechCommentAdmin)
xadmin.site.register(Collect,CollectAdmin)
xadmin.site.register(Message,MessageAdmin)
xadmin.site.register(Watched,WatchedAdmin)
from speech.models import Speech,Source

import xadmin
class SpeechAdmin(object):
    list_display=["name","time","view","collection","click","add_time"]
    search_field=["name","time","view","collection","click"]
    list_filter=["name","time","view","collection","click","add_time"]

class SourceAdmin(object):
    list_display=["name","speech","dowload","upload_time"]
    search_field=["name","speech"]
    list_filter=["name","speech","dowload","upload_time"]

xadmin.site.register(Speech,SpeechAdmin)
xadmin.site.register(Source,SourceAdmin)
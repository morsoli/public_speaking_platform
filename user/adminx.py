from user.models import EmailVerify,Banner
import xadmin
from xadmin import views
class EmailVerifyAdmin(object):
    list_display=["verifycode","email","send_type","send_time"]
    search_fields = ["verifycode","email","send_type"]
    list_filter=["verifycode","email","send_type","send_time"]

class BannerAdmin(object):
    list_display=["title","url","image","order","add_time"]
    search_fields = ["title","url","image","order"]
    list_filter=["title","url","image","order","add_time"]

class BaseSetting(object):
    enable_themes=True
    use_bootswatch = True

class GlobalSetting(object):
    site_title="公开演讲平台"
    site_footer="KNOWS356.COM"
    menu_style="accordion"
xadmin.site.register(EmailVerify,EmailVerifyAdmin)
xadmin.site.register(Banner,BannerAdmin)
xadmin.site.register(views.BaseAdminView,BaseSetting)
xadmin.site.register(views.CommAdminView,GlobalSetting)
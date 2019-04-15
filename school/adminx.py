from school.models import School,Teacher
import xadmin
class SchoolAdmin(object):
    list_display=["name","collection","click","city","add_time"]
    search_field=["name","collection","click","city"]
    list_filter=["name","collection","click","city","add_time"]
class TeacherAdmin(object):
    list_display=["name","status","school","collection","add_time"]
    search_field=["name","status","school","collection"]
    list_filter=["name","status","school","collection","add_time"]
xadmin.site.register(School,SchoolAdmin)
xadmin.site.register(Teacher,TeacherAdmin)
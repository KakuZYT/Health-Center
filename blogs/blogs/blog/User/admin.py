from django.contrib import admin

# Register your models here.
# from User.models import task
# from User.models import classies
#
# from User.models import User
#
#
#
# class UserCon(admin.ModelAdmin):
#     list_display = ('username','Student_name','phone','class_s','teacher')
#
#
# admin.site.register(task)
# admin.site.register(classies)
# admin.site.register(User,UserCon)
from User.models import classheath_text,classmental_text

from User.models import User
class ContactAdmin(admin.ModelAdmin):
    list_display = ('username','Student_name','phone','email','bweek','btime')

class Contacttext(admin.ModelAdmin):
    list_display = ('text_headline','date_added')
admin.site.register(User,ContactAdmin)
admin.site.register(classheath_text,Contacttext)
admin.site.register(classmental_text,Contacttext)
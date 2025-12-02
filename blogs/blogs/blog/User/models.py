from ckeditor_uploader.fields import RichTextUploadingField


from django.contrib.auth.models import AbstractUser
from django.db import models

# teacher = models.CharField(max_length=20, null=True, default="", blank=True)  # 用于储存班级


# Create your models here.
class book(models.Model):
    week = models.CharField(max_length=20)
    time = models.CharField(max_length=20)

class User(AbstractUser):
    #添加的字段
    Student_name = models.CharField(max_length=20, null=True) #用于储存教师和学生的姓名
    phone = models.CharField(max_length=20, null=True, unique=True) #用于手机号
    introduction = models.TextField(max_length=200, null=True) #用于储存个人介绍
    img = models.ImageField(upload_to='img/%Y/%m/%d/headicons') #用于储存头像
    class_s = models.CharField(max_length=15, null=True) #用于储存班级
    isteacher = models.BooleanField(default=False) #用于判断是否为老师
    task = RichTextUploadingField(verbose_name='正文',null=True,blank=True) #用于储存讯息
    bookid = models.IntegerField(default="-1")  #用于储存心理咨询id
    bweek = models.CharField(max_length=20,default=0,null=True,blank=True) #用于储存心理时间
    btime = models.CharField(max_length=20,null=True,blank=True) #用于储存心理时间
    class Meta(AbstractUser.Meta):
        swappable = 'AUTH_USER_MODEL'


class tasks(models.Model):
    class_s = models.CharField(max_length=15, default=None) #所属班级
    task = RichTextUploadingField(verbose_name='正文')
    teacher = models.CharField(default=None, max_length=20)



class classies(models.Model):
    class_s = models.CharField(max_length=15, default=None)
    teacher = models.CharField(default=None, max_length=20)
    teacherid = models.CharField(default=None, max_length=100)


class tasktostudent(models.Model):
    # 学号
    username = models.CharField(max_length=100, null=True)
    # 任务
    task = RichTextUploadingField(verbose_name='正文')
    # 完成
    taskfinish = models.BooleanField(default=False, null=True)
    taskid = models.IntegerField()
    teacher = models.CharField(default=None, max_length=20, null=True)

class classheath_text(models.Model):
    viewnum = models.IntegerField(default=0)
    text_headline = models.CharField(default=None, max_length=20, null=True)
    img = models.ImageField(upload_to='text/%Y/%m/%d/headicons')
    text = RichTextUploadingField(verbose_name='正文')
    date_added = models.DateTimeField(auto_now_add=True)

class classmental_text(models.Model):
    text_headline = models.CharField(default=None, max_length=20, null=True)
    img = models.ImageField(upload_to='text/%Y/%m/%d/headicons')
    text = RichTextUploadingField(verbose_name='正文')
    date_added = models.DateTimeField(auto_now_add=True)




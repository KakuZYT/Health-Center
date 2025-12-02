import os
from json import dumps

from PIL import Image
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.decorators.csrf import csrf_protect, csrf_exempt

# Create your views here.
from User.models import User

# 注册页面

from User.models import tasktostudent

from User.models import tasks

from User.models import classies

from User.models import book


def join(request):
    erro = ""
    if request.method == "GET":
        return render(request, 'join.html')
    elif request.POST:
        if 'join' in request.POST:
            username = request.POST.get("username")
            password = request.POST.get("password")
            phone = request.POST.get("phone")
            introduction = request.POST.get("introduction", "")
            class_s = request.POST.get("class_s", "")
            Student_name = request.POST.get("studentname", "")
            if class_s == "":
                return render(request, 'join.html', {'erro': '班级不能为空'})
            try:
                User.objects.get(username=username)
                return render(request, 'join.html', {'erro': '用户已存在'})
            except:
                try:
                    User.objects.get(phone=phone)
                    return render(request, 'join.html', {'erro': '手机号已存在'})
                except:
                    User.objects.create_user(username=username, password=password, phone=phone,
                                             introduction=introduction,
                                             img="defualtheader.jpeg", class_s=class_s, Student_name=Student_name)
                    c = tasks.objects.filter(class_s="all")
                    t = tasks.objects.filter(class_s=class_s)
                    print(c)
                    for s in c:
                        ttt = tasktostudent()
                        ttt.username = username
                        ttt.task = s.task
                        ttt.taskid = s.id
                        ttt.teacher = s.teacher
                        ttt.save()
            responce = HttpResponseRedirect(reverse('user:login'))
            return responce
        elif "cancel" in request.POST:
            responce = HttpResponseRedirect(reverse('user:login'))
            return responce


# 登陆页面
def login(request):
    erro = "学号工号或密码错误"
    if request.method == "GET":
        if request.user.is_superuser:
            return render(request, 'indexr.html')
        elif request.user.username!="":
            context={
                'image_mine':request.user.img,
                'Student_name':request.user.Student_name
            }
            return render(request,"indesh.html",context=context)
        else:
            return render(request, 'indexs.html')
    elif request.POST:
        if "login" in request.POST:
            username = request.POST.get("username")
            password = request.POST.get("password")
            user = auth.authenticate(username=username, password=password)
            if user != None:
                u = auth.login(request, user)
                if user.isteacher == True:
                    responce = HttpResponseRedirect(reverse('user:mineteacher'))
                else:
                    # phone = user.phone
                    # introduction = user.introduction
                    responce = HttpResponseRedirect(reverse('user:mine'))
                return responce
            else:
                return render(request, 'indexs.html', {'erro': erro})
                return responce
        elif "join" in request.POST:
            responce = HttpResponseRedirect(reverse('user:join'))
            return responce


def setpassword(request):
    if request.method == "GET":
        return render(request, "setpassword.html")
    if request.POST:
        if 'change' in request.POST:
            username = request.POST.get("username")
            phone = request.POST.get("phone")
            password = request.POST.get("password")
            u = User.objects.get(username=username)
            if u != None:
                if u.phone == phone:
                    u.set_password(password)
                    u.save()
                    return HttpResponseRedirect(reverse("indexs.html"))
                else:
                    return render(request, "setpassword.html", {'erro': "手机号或邮箱错误"})
            return render(request, "setpassword.html", {'erro': "没有此用户"})
        elif 'cancel' in request.POST:
            return HttpResponseRedirect(reverse("user:login"))


# 个人页面
def mine(request):
    res = request.user
    if request.method == "GET":
        # 拿取对象
        # 获得所有数据
        tasksall = tasktostudent.objects.filter(username=res.username)
        paginator = Paginator(tasksall, 3)  # 每一页3条数据
        page = request.GET.get('page')
        try:
            contacts = paginator.page(page)  # contacts为Page对象！
        except PageNotAnInteger:
            # If page is not an integer, deliver first page.
            contacts = paginator.page(1)
        except EmptyPage:
            # If page is out of range (e.g. 9999), deliver last page of results.
            contacts = paginator.page(paginator.num_pages)
        context = {
            'Student_name': res.Student_name,
            'username': res.username,
            'class_s': res.class_s,
            'introduction': res.introduction,
            'task': contacts,
            'pagerange': paginator.page_range,
            'image_mine': "/static/upload/" + res.img.url,
            'btime':res.btime,
            'bweek':res.bweek
        }
        return render(request, 'mine.html', context=context)
    elif request.POST:
        if 'logout' in request.POST:
            # 退出登陆
            auth.logout(request)
            return HttpResponseRedirect(reverse('user:login'))
        elif 'edit' in request.POST:
            return HttpResponseRedirect(reverse("user:edit"))
        elif 'ok' in request.POST:
            id = request.POST.get("ok")
            taskf = tasktostudent.objects.filter(username=res.username).get(taskid=id)
            taskf.taskfinish = True
            taskf.save()
            return HttpResponseRedirect(reverse('user:mine'))


def edit(request):
    res = request.user
    if request.method == "GET":
        return render(request, "edit.html")
    elif request.POST:
        if 'ok' in request.POST:
            phone = request.POST.get("phone")
            email = request.POST.get("email")
            introduction = request.POST.get("introduction")
            res.phone = phone
            res.email = email
            res.introduction = introduction
            res.save()
            if res.isteacher == 1:
                return HttpResponseRedirect(reverse("user:mineteacher"))
            return HttpResponseRedirect(reverse("user:mine"))
        elif 'cancel' in request.POST:
            if res.isteacher == 1:
                return HttpResponseRedirect(reverse("user:mineteacher"))
            return HttpResponseRedirect(reverse("user:mine"))


def mineteacher(request):
    if request.method == "GET":
        # 拿取对象
        res = request.user
        tasksall = tasks.objects.filter(teacher=res.Student_name)
        paginator = Paginator(tasksall, 3)  # 每一页3条数据
        page = request.GET.get('page')
        try:
            contacts = paginator.page(page)  # contacts为Page对象！
        except PageNotAnInteger:
            # If page is not an integer, deliver first page.
            contacts = paginator.page(1)
        except EmptyPage:
            # If page is out of range (e.g. 9999), deliver last page of results.
            contacts = paginator.page(paginator.num_pages)
        context = {
            'Student_name': res.Student_name,
            'username': res.username,
            'class_s': res.class_s,
            'introduction': res.introduction,
            'task': contacts,
            'pagerange': paginator.page_range,
            'image_mine': "/static/upload/" + res.img.url,

        }
        return render(request, 'mineteacher.html', context=context)
    elif request.POST:
        if 'logout' in request.POST:
            # 退出登陆
            auth.logout(request)
            return HttpResponseRedirect(reverse('user:login'))
        elif 'edit' in request.POST:
            return HttpResponseRedirect(reverse("user:edit"))
        elif 'cancel' in request.POST:
            id = request.POST.get("cancel")
            tasks.objects.filter(pk=id).delete()
            tasktostudent.objects.filter(taskid=id).delete()
            return HttpResponseRedirect(reverse('user:mineteacher'))
        elif 'check' in request.POST:
            id = request.POST.get("check")
            # 获取学生id
            finishid = tasktostudent.objects.filter(taskid=id).filter(taskfinish=False)
            arrunfinishname = []
            for f in range(0, len(finishid)):
                arrunfinishname.append(finishid[f].username)
            context = {
                'arrunfinishname': '',
            }
            return HttpResponse(arrunfinishname)
            # return HttpResponseRedirect(reverse('user:mineteacher'))


def taskeditor(request):
    res = request.user
    if request.method == "GET":
        classfor = classies.objects.filter(teacherid=res.username)
        context = {
            'classfor': classfor
        }
        return render(request, 'taskeditor.html', context=context)
    elif request.method == 'POST':
        task = tasks()
        taskcom = request.POST.get("editor")
        class_s = request.POST.get("classchoice")
        task.teacher = res.Student_name
        task.task = taskcom
        task.class_s = class_s
        task.save()
        # 拿去本班学生
        if class_s == 'all':
            student = User.objects.filter(isteacher=False)
        else:
            student = User.objects.filter(isteacher=False).filter(class_s=class_s)
        taski = tasks.objects.filter(class_s=class_s).filter(task=taskcom).filter(teacher=res.Student_name).values("id")
        # 储存
        for s in range(0, len(student)):
            ttt = tasktostudent()
            ttt.username = student[s].username
            ttt.task = taskcom
            ttt.taskid = taski[0]['id']
            ttt.teacher = res.Student_name
            ttt.save()
        return HttpResponseRedirect(reverse("user:mineteacher"))


def uploadicon(request):
    res = request.user
    if request.method == 'GET':
        return render(request, 'uploadicon.html')
    elif request.POST:
        if 'up' in request.POST:
            icon = request.FILES.get("icon")
            # with open("static/"+res.username+".jpeg","wb") as save_file:
            #     for part in icon.chunks():
            #         save_file.write(part)
            #         save_file.flush()
            res.img = icon
            res.save()
            image = Image.open(res.img)
            width = image.width
            height = image.height
            rate = 1.0  # 压缩率

            # 根据图像大小设置压缩率
            if width >= 2000 or height >= 2000:
                rate = 0.06
            elif width >= 1000 or height >= 1000:
                rate = 0.1
            elif width >= 500 or height >= 500:
                rate = 0.2

            width = int(width * rate)  # 新的宽
            height = int(height * rate)  # 新的高

            image.thumbnail((width, height), Image.ANTIALIAS)  # 生成缩略图
            image.save('static/upload/' + str(res.img), 'JPEG')  # 保存到原路径
            res.save()
            if res.isteacher == 1:
                return HttpResponseRedirect(reverse("user:mineteacher"))
            return HttpResponseRedirect(reverse("user:mine"))
        elif 'cancel' in request.POST:
            if res.isteacher == 1:
                return HttpResponseRedirect(reverse("user:mineteacher"))
            return HttpResponseRedirect(reverse("user:mine"))


@login_required
def uploadimg(request):
    imgfile = request.FILES.get("upload")  # 拿到文件对象
    print(imgfile)
    # chunks向上面生成的路径保存数据
    with open("static/" + imgfile.name, "wb") as save_file:
        for part in imgfile.chunks():
            save_file.write(part)
            save_file.flush()
    # 回显数据
    response = {
        "uploaded": 1,
        "fileName": imgfile.name,
        "url": '/static/' + imgfile.name
    }
    return HttpResponse(dumps(response))

def bookdo(request):
    books = book()
    res =request.user
    if request.method=="GET":
        return render(request,"books.html")
    elif request.POST:
        if 'ok' in request.POST:
            if res.bookid <= 0:
                books.week = request.POST.get("weekss")
                books.time = request.POST.get("time")
                books.save()
                res.bookid = books.id
                res.bweek = books.week
                res.btime = books.time
                res.save()
                return HttpResponseRedirect(reverse("user:login"))
            else:
                return render(request,"books.html",{"msg":"您已预定无法重复预定"})
        elif 'cancel' in request.POST:
            if res.isteacher == 1:
                return HttpResponseRedirect(reverse("user:mineteacher"))
            return HttpResponseRedirect(reverse("user:mine"))

def about(request):
    return render(request,"about.html")

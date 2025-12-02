from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

# Create your views here.
from django.urls import reverse

from User.models import classheath_text

from User.models import classmental_text

from User.models import book


def classheath(request):
    cht = classheath_text.objects.all()
    paginator = Paginator(cht, 10)  # 每一页10条数据
    page = request.GET.get('page')
    try:
        contacts = paginator.page(page)  # contacts为Page对象！
    except PageNotAnInteger:
        # If page is not an integer, deliver first page.
        contacts = paginator.page(1)
    except EmptyPage:
        # If page is out of range (e.g. 9999), deliver last page of results.
        contacts = paginator.page(paginator.num_pages)
    context ={
        'text':contacts,
        'pagerange':paginator.page_range
    }
    return render(request,"classheath.html",context=context)
def viewtext(request,id):
    text = classheath_text.objects.get(id = id)
    text.viewnum+=1
    text.save()
    return render(request,"viewtext.html",{'t':text})

def classmental(request):
    cht = classmental_text.objects.all()
    paginator = Paginator(cht, 10)  # 每一页10条数据
    page = request.GET.get('page')
    try:
        contacts = paginator.page(page)  # contacts为Page对象！
    except PageNotAnInteger:
        # If page is not an integer, deliver first page.
        contacts = paginator.page(1)
    except EmptyPage:
        # If page is out of range (e.g. 9999), deliver last page of results.
        contacts = paginator.page(paginator.num_pages)
    context ={
        'text':contacts,
        'pagerange':paginator.page_range
    }
    return render(request,"classheath.html",context=context)
def viewtextmt(request,id):
    text = classmental_text.objects.get(id = id)
    text.viewnum+=1
    text.save()
    return render(request,"viewtext.html",{'t':text})


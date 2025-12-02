from django.conf import settings
from django.conf.urls import url
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from django.views.static import serve

from . import views
from django.contrib import admin
from django.urls import path, include
from django.views import static

from django.conf import settings

urlpatterns = [
    path('join/',views.join,name="join"),
    path('',views.login,name="login"),
    path('setpassword/', views.setpassword, name="setpassword"),
    path('uploadicon/', views.uploadicon, name="uploadicon"),
    path('mine/',views.mine,name="mine"),
    path('mineteacher/',views.mineteacher,name="mineteacher"),
    path('taskeditor/',views.taskeditor,name="taskeditor"),
    path('edit/',views.edit,name="edit"),
    path('about/',views.about,name="about"),
    path('uploadimg/',views.uploadimg),
    path('book/', views.bookdo, name="book"),
    url(r'^static/(?P<path>.*)$', static.serve, {'document_root': settings.STATIC_ROOT }, name='static')
]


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
    path('classheath/',views.classheath,name="classheath"),
    path('classmental/',views.classmental,name="classmental"),
    path('viewtext/(?P<id>\d+)',views.viewtext,name="viewtext"),
    path('viewtextmt/(?P<id>\d+)',views.viewtextmt,name="viewtextmt"),
    url(r'^static/(?P<path>.*)$', static.serve, {'document_root': settings.STATIC_ROOT}, name='static')
]


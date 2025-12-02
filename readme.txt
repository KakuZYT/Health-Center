安装python3

text
sudo apt install python3
使用 pip安装虚拟环境和包

text
sudo pip3 install virtualenv
sudo pip3 install django
sudo pip3 install django-ckeditor
sudo pip3 install django-tinymce
sudo pip3 install django-js-asset
sudo pip3 install Django-pillow
进入blogs目录

text
cd /blogs
启动虚拟环境

text
cd venv/bin
source activate
返回项目最上层目录

text
cd
进入blog目录

text
cd blogs/blog
启动服务器

text
sudo python manage.py runserver ip地址:端口号

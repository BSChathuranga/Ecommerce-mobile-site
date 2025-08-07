
from django.contrib import admin
from django.urls import path, include#step 2 we add the url part just import the "include" keyword after that add pattern here
from . import settings
from django.conf.urls.static import static#update the urls.py import the satic files
from django.contrib.staticfiles.urls import staticfiles_urlpatterns#stataic file in app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('store/', include("store.urls")),#step 2 afte import the iclude keyword add the store app url we add this url after access the name well see out put
]
urlpatterns += staticfiles_urlpatterns()#after url pattern

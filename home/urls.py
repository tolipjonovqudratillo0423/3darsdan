from django.urls import path
from .views import home,properties,contact
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('' ,home ,name="home"),
    path("properties/",properties ,name="p"),
    path('contact/' ,contact ,name='c'),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
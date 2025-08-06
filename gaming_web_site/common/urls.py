from django.urls import path

from gaming_web_site.common import views

urlpatterns = [
    path('', views.home, name='home'),
]
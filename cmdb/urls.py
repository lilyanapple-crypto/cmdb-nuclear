from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cmdb/', views.cmdb, name='cmdb'),
]



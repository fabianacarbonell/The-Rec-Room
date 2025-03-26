from django.urls import path
from . import views

urlpatterns = [
    path('<str:pagename>/', views.content, name='index'),
    path('', views.index, name='index'),
]
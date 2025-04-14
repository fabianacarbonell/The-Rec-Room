from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact, name='contact'),
    path('<str:pagename>/', views.content, name='pages-content'),
    path('', views.index, name='pages-index'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('recs/', views.Recs.as_view(), name='recs'),
    path('ratings/', views.Ratings.as_view(), name='ratings'),
    path('', views.index, name='extra-index'),
]
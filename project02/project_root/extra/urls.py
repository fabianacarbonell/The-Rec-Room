from django.urls import path
from . import views
from .views import AddShowView, AllShowsView
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-show/', AddShowView.as_view(), name='add_show'),
    path('all-shows/', AllShowsView.as_view(), name='all_shows'),
    path('recs/', views.Recs.as_view(), name='recs'),
    path('ratings/', views.Ratings.as_view(), name='ratings'),
    path('show/<int:pk>/update/', views.ShowUpdate.as_view(), name='show_update'),
    path('show/<int:pk>/delete/', views.ShowDelete.as_view(), name='show_delete'),
    path('', views.index, name='extra-index'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
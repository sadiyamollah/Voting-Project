from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='login'),
    path('register/', views.register, name='register'),
    path('vote/', views.vote, name='vote'),
    path('result/', views.result, name='result'),
    path('logout/',views.user_logout,name='logout')
]

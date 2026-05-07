from django.urls import path

from . import views

urlpatterns = [
    path('varosok', views.varosok, name='varosok'),
    path('utca/<str:_varosNev>/', views.utcak, name='utcak'),
    path('bejelentesek/', views.bejelentesek, name='bejelentesek ')
]
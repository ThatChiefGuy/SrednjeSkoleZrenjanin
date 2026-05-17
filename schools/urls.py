from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('school/<int:id>/', views.school_majors, name='school_majors'),
    path('kalkulator-bodova/', views.kalkulator_bodova, name='kalkulator_bodova'),
    path('mapa/', views.map, name='mapa'),
]
from django.urls import path
from . import views  # импортируем views из текущей папки

urlpatterns = [
    path('', views.home, name='home'),
    path('calculator/', views.calculator, name='calculator'),
    path('sqrt/', views.sqrt_view, name='sqrt'),
    path('quadratic/', views.quadratic, name='quadratic'),
]
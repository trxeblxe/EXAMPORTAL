from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('form/', views.exam_form, name='exam_form'),
    path('success/', views.success, name='success'),
]

from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.PYQsHome, name='PYQsHome'),
    path('<int:pk>/', views.question_paper_detail, name='question_paper_detail'),
]

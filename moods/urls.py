
from django.urls import path
from . import views

urlpatterns = [
    path('', views.mood_list, name='mood_list'),
    path('add/', views.add_mood, name='add_mood'),
]

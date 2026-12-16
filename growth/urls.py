
from django.urls import path
from . import views

urlpatterns = [
    path('', views.growth_list, name='growth_list'),
    path('add/', views.add_goal, name='add_goal'),
    path('edit/<int:goal_id>/', views.edit_goal, name='edit_goal'),
    path('delete/<int:goal_id>/', views.delete_goal, name='delete_goal'),
]

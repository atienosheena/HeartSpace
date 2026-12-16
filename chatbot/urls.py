
from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_home, name='chat_home'),
    path('new/', views.start_chat, name='start_chat'),
    path('<int:session_id>/', views.open_chat, name='open_chat'),
]

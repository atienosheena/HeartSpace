
from django.contrib import admin
from django.urls import path, include

from dashboard import views
from dashboard import admin_views


admin.site.site_header = "HeartSpace Administration"
admin.site.site_title = "HeartSpace Admin"
admin.site.index_title = "Welcome to HeartSpace Management"


urlpatterns = [
    path('admin/overview/', admin_views.admin_dashboard, name='admin_dashboard'),
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),
    path('dashboard/', views.user_dashboard, name='dashboard'),

    path('', include('accounts.urls')),
    path('journal/', include('journal.urls')),
    path('moods/', include('moods.urls')),
    path('chat/', include('chatbot.urls')),
    path('growth/', include('growth.urls')),
    path('resources/', include('resources.urls')),
]

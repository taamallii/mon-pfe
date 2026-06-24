from django.urls import path
from accounts.views import login_view, logout_view, admin_dashboard, device_config_json, save_device_config

urlpatterns = [
    path('', login_view, name='login'),
    path('dashboard/', admin_dashboard, name='dashboard'),
    path('logout/', logout_view, name='logout'),
    path('device/<str:device_name>/json', device_config_json, name='device_config_json'),
    path('device/<str:device_name>/save', save_device_config, name='save_device_config'),
]

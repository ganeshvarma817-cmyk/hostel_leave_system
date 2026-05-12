from django.urls import path
from . import views


urlpatterns = [
path('', views.index, name='home'),
path('register/', views.register_view, name='register'),
path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),
path('apply/', views.apply_leave, name='apply_leave'),
path('status/', views.leave_status, name='leave_status'),
path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
path('approve/<int:pk>/', views.approve_leave, name='approve_leave'),
path('reject/<int:pk>/', views.reject_leave, name='reject_leave'),
]
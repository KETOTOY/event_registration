from django.urls import path
from . import views

urlpatterns = [

    # ── CUSTOMER ──
    path('', views.main, name='main'),
    path('events/', views.event, name='event'),
    path('about/', views.about, name='about'),
    path('resident-login/', views.resident_login, name='resident_login'),

    # ── ADMIN ──
    path('admin-login/', views.login, name='admin-login'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.staff_logout, name='logout'),

    # ── STAFF CRUD ──
    path('staff/', views.staff_list, name='staff_list'),
    path('staff/add/', views.staff_add, name='staff_add'),
    path('staff/edit/<int:official_id>/', views.staff_edit, name='staff_edit'),
    path('staff/delete/<int:official_id>/', views.staff_delete, name='staff_delete'),

]
from django.urls import path
from . import views

urlpatterns = [
    # Static Template URLs
    path('', views.doctor_home, name='doctor_home'),
    path('details/', views.doctor_details, name='doctor_details'),
    path('profile/', views.doctor_profile, name='doctor_profile'),
    path('contact/', views.doctor_contact, name='doctor_contact'),

    # API URLs
    path('api/', views.api_home, name='api_home'),
    path('api/details/', views.api_details, name='api_details'),
    path('api/add/', views.api_add, name='api_add'),
    path('api/update/', views.api_update, name='api_update'),
    path('api/delete/', views.api_delete, name='api_delete'),

    # Dynamic URLs
    path('<int:doctor_id>/', views.doctor_id_detail, name='doctor_id_detail'),
    path('<str:name>/', views.doctor_name_detail, name='doctor_name_detail'),
]

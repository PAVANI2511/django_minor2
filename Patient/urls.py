from django.urls import path
from . import views

urlpatterns = [
    # Static Template URLs
    path('', views.patient_home, name='patient_home'),
    path('details/', views.patient_details, name='patient_details'),
    path('report/', views.patient_report, name='patient_report'),
    path('bill/', views.patient_bill, name='patient_bill'),

    # API URLs
    path('api/', views.api_home, name='api_home'),
    path('api/details/', views.api_details, name='api_details'),
    path('api/add/', views.api_add, name='api_add'),
    path('api/update/', views.api_update, name='api_update'),
    path('api/delete/', views.api_delete, name='api_delete'),

    # Dynamic URLs
    path('<int:patient_id>/', views.patient_id_detail, name='patient_id_detail'),
    path('<str:name>/', views.patient_name_detail, name='patient_name_detail'),
]

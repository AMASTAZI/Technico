from django.urls import path
from .import views

urlpatterns = [
   path('dash/', views.dash, name='dash'),
   path('notifications/', views.technician_notifications, name='technician_notifications'),
    path('payments/', views.technician_payments, name='technician_payments'),
    path('account/', views.technician_account, name='technician_account'),
    path('catalogue/', views.technician_catalogue, name='technician_catalogue'),
    path('intervention/accept/<int:intervention_id>/', views.accept_intervention, name='accept_intervention'),
    path('intervention/refuse/<int:intervention_id>/', views.refuse_intervention, name='refuse_intervention'),
    path('intervention/cancel/<int:intervention_id>/', views.cancel_intervention, name='cancel_intervention'),
    path('catalogue/edit/<int:catalogue_id>/', views.edit_catalogue, name='edit_catalogue'),
    path('catalogue/delete/<int:catalogue_id>/', views.delete_catalogue, name='delete_catalogue'),
    
]

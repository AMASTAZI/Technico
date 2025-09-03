from django.urls import path
from .import views

urlpatterns = [
    path('home/', views.home, name='home'),
    #l'urls pour la liste des techniciens
    path('techniciens/', views.liste_techniciens, name='liste_techniciens'),
    #l'urls pour la demande d'intervention
    path('demande_intervention/<int:technicien_id>/', views.demande_intervention, name='demande_intervention'),

    
]

from django.db import models
import datetime
from django.contrib.auth.models import AbstractUser
from datetime import datetime, timezone

# Create your models here.

class Utilisateur(AbstractUser):

    #les choix pour les champs nécessitant un choix
    ETAT_COMPTE_CHOICES = [
        ('A', 'Active'),
        ('D', 'Desactive'),
    ]

    PRIVILEGE_UTILISATEUR_CHOICES = [
        ('T', 'Technicien'),
        ('AD', 'Administrateur'),
        ('C', 'Client'),
    ]

    AFFICHE_UTILISATEUR_CHOICES = [
        ('A', 'Affiche'),
        ('C', 'Cache'),
    ]

    username = models.CharField(max_length=255)
    nom = models.CharField(max_length=255)
    prenom = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    tel =  models.IntegerField(null=True)
    ville = models.CharField(max_length=255)
    sexe = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    etatCompte = models.CharField(max_length=100, choices=ETAT_COMPTE_CHOICES)
    DateCreation = models.DateTimeField(default=datetime.now())
    privilege = models.CharField(max_length=100, choices=PRIVILEGE_UTILISATEUR_CHOICES)
    affiche = models.CharField(max_length=100, choices=AFFICHE_UTILISATEUR_CHOICES, default='Affiche')
    derniere_modification = models.CharField(max_length=100, null=True)
    heure_derniere_modification = models.DateTimeField(null=True)

    #configurons les constantes pour nos utilisateurs
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "nom", "prenom", "password", "etatCompte", "privilege", "tel"]

    def __str__(self):
        return self.email
    
    def get_full_name(self):
        return f"{self.username}"

class Technicien(Utilisateur):
    experience = models.CharField(max_length=50)
    specialite = models.ForeignKey('Specialite', on_delete=models.SET_NULL, null=True)
    
    approuve = models.BooleanField(default=False)

    def gerer_demande_intervention(self):
        pass

    def historique_demande_intervention(self):
        pass

class Client(Utilisateur):
   idclt= models.AutoField(primary_key=True, unique=True)
   
   def faire_demande_intervention(self):
       pass

   def consulter_techniciens(self):
        pass
        
   def historique_demande_intervention(self):
        pass

class Administrateur(Utilisateur):
    idadmin = models.AutoField(primary_key=True, unique=True)
    
    def gerer_profil_technicien(self):
        pass

    def gerer_utilisateurs(self):
        pass

    def gerer_techniciens(self):
        pass

class Intervention(models.Model):
    STATUT_CHOICE = [
        ('En attente','En attente'),
        ('En cours','En cours'),
        ('Refusée','Refusée'),
        ('Terminée','Terminée'),
    ]
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='interventions')
    technicien = models.ForeignKey(Technicien, on_delete=models.CASCADE, related_name='interventions')
    service = models.ForeignKey('Service', on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    statut = models.CharField(max_length=50, choices=STATUT_CHOICE, default='En attente')

    def annuler_intervention(self):
        pass

    def creer_intervention(self):
        pass

    def ajouter_commentaire(self):
        pass

    def evaluer_intervention(self):
        pass

class Service(models.Model):
    nom = models.CharField(max_length=100)

    def ajuster_service(self):
        pass

    def proposer_service(self):
        pass

    def modifier_service(self):
        pass

class Specialite(models.Model):
    nom = models.CharField(max_length=100)

    def ajouter_specialite(self):
        pass

    def supprimer_specialite(self):
        pass

    def modifier_specialite(self):
        pass

class Notification(models.Model):
    utilisateur = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name='notifications')
    message = models.CharField(max_length=255)
    date_ajout = models.DateTimeField(auto_now_add=True)

    def supprimer_notification(self):
        pass

    def consulter_notification(self):
        pass

class Catalogue(models.Model):
    libelle = models.CharField(max_length=100)
    image = models.ImageField("Image", upload_to="catalogue/", null=True, blank=True)
    Technicien = models.ForeignKey(Technicien, on_delete=models.CASCADE,null=True, blank=True, related_name='catalogues')

    def ajouter_catalogue(self):
        pass

    def supprimer_catalogue(self):
        pass

    def modifier_catalogue(self):
        pass

class Paiement(models.Model):
    technicien = models.ForeignKey(Technicien, on_delete=models.CASCADE)
    operateur = models.CharField(max_length=50)  # MTN, Orange, etc.
    numero_tel = models.CharField(max_length=20)
    date_paiement = models.DateTimeField(default=datetime.now())
    montant = models.DecimalField(max_digits=10, decimal_places=2)  # Montant payé
    statut = models.CharField(max_length=20, choices=[('Effectué', 'Effectué'), ('En attente', 'En attente')], default='En attente')

class Evaluation(models.Model):
    intervention = models.OneToOneField(Intervention, on_delete=models.CASCADE)
    commentaire = models.TextField()
    note = models.IntegerField()

#la classe pour abonnement
class Abonnement(models.Model):
    idAbon = models.AutoField(primary_key=True)
    technicien = models.ForeignKey(Technicien, on_delete=models.CASCADE)
    date_debut = models.DateField()
    date_fin = models.DateField()

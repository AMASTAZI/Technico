from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from bd.models import Technicien, Intervention, Notification, Paiement, Abonnement, Catalogue
from django.contrib import messages
from datetime import datetime







@login_required
def dash(request):
    interventions = Intervention.objects.filter(technicien=request.user)
    return render(request, 'demandes.html', {'interventions': interventions})

@login_required
def accept_intervention(request, intervention_id):
    intervention = get_object_or_404(Intervention, id=intervention_id, technicien=request.user)
    if intervention.statut == 'En attente':
        intervention.statut = 'En cours'
        intervention.save()
        Notification.objects.create(
            utilisateur=intervention.client,
            message=f"Votre demande d'intervention a été acceptée par {request.user.get_full_name()}."
        )
        messages.success(request, "Demande acceptée.")
    return redirect('dash')

@login_required
def refuse_intervention(request, intervention_id):
    intervention = get_object_or_404(Intervention, id=intervention_id, technicien=request.user)
    if intervention.statut == 'En attente':
        intervention.statut = 'Refusée'
        intervention.save()
        Notification.objects.create(
            utilisateur=intervention.client,
            message=f"Votre demande d'intervention a été refusée par {request.user.get_full_name()}."
        )
        messages.success(request, "Demande refusée.")
    return redirect('dash')

@login_required
def cancel_intervention(request, intervention_id):
    intervention = get_object_or_404(Intervention, id=intervention_id, technicien=request.user)
    if intervention.statut == 'En cours':
        intervention.statut = 'Refusée'
        intervention.save()
        Notification.objects.create(
            utilisateur=intervention.client,
            message=f"Votre intervention a été annulée par {request.user.get_full_name()}."
        )
        messages.success(request, "Intervention annulée.")
    return redirect('dash')

@login_required
def technician_notifications(request):
    notifications = Notification.objects.filter(utilisateur=request.user).order_by('-date_ajout')
    return render(request, 'notifications.html', {'notifications': notifications})

@login_required
def technician_payments(request):
    paiements = Paiement.objects.filter(technicien=request.user)
    abonnement = Abonnement.objects.filter(technicien=request.user).first()
    return render(request, 'paiements.html', {'paiements': paiements, 'abonnement': abonnement})


@login_required
def technician_account(request):
    if request.method == 'POST':
        user = request.user
        user.nom = request.POST.get('nom')
        user.prenom = request.POST.get('prenom')
        user.tel = request.POST.get('tel')
        user.ville = request.POST.get('ville')
        if request.POST.get('password'):
            user.set_password(request.POST.get('password'))
        if request.FILES.get('image'):
            user.image = request.FILES.get('image')
        user.save()
        messages.success(request, "Profil mis à jour.")
        return redirect('technician_account')
    return render(request, 'compte.html')

@login_required
def technician_catalogue(request):
    if request.method == 'POST':
        libelle = request.POST.get('libelle')
        image = request.FILES.get('image')
        Catalogue.objects.create(
            libelle=libelle,
            image=image,
            Technicien=request.user
        )
        messages.success(request, "Service ajouté au catalogue.")
        return redirect('technician_catalogue')
    catalogues = Catalogue.objects.filter(Technicien=request.user)
    return render(request, 'catalogue.html', {'catalogues': catalogues})

@login_required
def edit_catalogue(request, catalogue_id):
    catalogue = get_object_or_404(Catalogue, id=catalogue_id, Technicien=request.user)
    if request.method == 'POST':
        catalogue.libelle = request.POST.get('libelle')
        if request.FILES.get('image'):
            catalogue.image = request.FILES.get('image')
        catalogue.save()
        messages.success(request, "Service mis à jour.")
        return redirect('technician_catalogue')
    return render(request, 'catalogue.html', {'catalogues': Catalogue.objects.filter(Technicien=request.user)})

@login_required
def delete_catalogue(request, catalogue_id):
    catalogue = get_object_or_404(Catalogue, id=catalogue_id, Technicien=request.user)
    catalogue.delete()
    messages.success(request, "Service supprimé.")
    return redirect('technician_catalogue')
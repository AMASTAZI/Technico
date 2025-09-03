from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

# fonction de l'accueil
@login_required
def home(request):
    if request.user.is_authenticated:
        return render(request, 'home.html')
    else:

        return redirect('login')



#fonctionnalité

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg
from bd.models import Client, Technicien, Service, Specialite, Intervention, Notification, Paiement
from clients.forms import InterventionForm, PaiementForm, ProfilForm



@login_required
def client_home(request):
    client = get_object_or_404(Client, email=request.user.email)
    context = {
        'client': client,
    }
    return render(request, 'client_home.html', context)

@login_required
def liste_techniciens(request):
    client = get_object_or_404(Client, email=request.user.email)
    techniciens = Technicien.objects.filter(approuve=True)
    specialites = Specialite.objects.all()
    # Calculate average evaluation note for each technician
    techniciens_with_avg = []
    for technicien in techniciens:
        avg_note = technicien.interventions.aggregate(avg_note=Avg('evaluation__note'))['avg_note']
        techniciens_with_avg.append({
            'technicien': technicien,
            'avg_note': avg_note if avg_note is not None else 'Non évalué'
        })
    context = {
        'client': client,
        'techniciens_with_avg': techniciens_with_avg,
        'specialites': specialites,
    }
    return render(request, 'liste_techniciens.html', context)



@login_required
def demande_intervention(request, technicien_id=None):
    client = get_object_or_404(Client, email=request.user.email)
    techniciens = Technicien.objects.filter(approuve=True)
    services = Service.objects.all()
    
    if request.method == 'POST':
        form = InterventionForm(request.POST)
        if form.is_valid():
            intervention = form.save(commit=False)
            intervention.client = client
            if technicien_id:
                intervention.technicien = get_object_or_404(Technicien, id=technicien_id)
            intervention.save()
            Notification.objects.create(
                utilisateur=intervention.technicien or client,
                message=f"Nouvelle demande d'intervention de {client.get_full_name()}"
            )
            messages.success(request, "Demande d'intervention envoyée avec succès !")
            return redirect('client_home')
    else:
        form = InterventionForm()
    
    context = {
        'client': client,
        'techniciens': techniciens,
        'services': services,
        'form': form,
    }
    return render(request, 'demande_intervention.html', context)

@login_required
def notifications(request):
    client = get_object_or_404(Client, email=request.user.email)
    notifications = client.notifications.all()
    context = {
        'client': client,
        'notifications': notifications,
    }
    return render(request, 'notifications.html', context)

@login_required
def supprimer_notification(request, notification_id):
    notification = get_object_or_404(Notification, id=notification_id, utilisateur__email=request.user.email)
    notification.delete()
    messages.success(request, "Notification supprimée avec succès !")
    return redirect('notifications')

@login_required
def historique_demandes(request):
    client = get_object_or_404(Client, email=request.user.email)
    interventions = client.interventions.all()
    context = {
        'client': client,
        'interventions': interventions,
    }
    return render(request, 'historique_demandes.html', context)

@login_required
def details_intervention(request, intervention_id):
    client = get_object_or_404(Client, email=request.user.email)
    intervention = get_object_or_404(Intervention, id=intervention_id, client=client)
    context = {
        'client': client,
        'intervention': intervention,
    }
    return render(request, 'details_intervention.html', context)

@login_required
def modifier_profil(request):
    client = get_object_or_404(Client, email=request.user.email)
    if request.method == 'POST':
        form = ProfilForm(request.POST, request.FILES, instance=client)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil mis à jour avec succès !")
            return redirect('profil')
    else:
        form = ProfilForm(instance=client)
    
    context = {
        'client': client,
        'form': form,
    }
    return render(request, 'profil.html', context)

@login_required
def effectuer_paiement(request):
    client = get_object_or_404(Client, email=request.user.email)
    if request.method == 'POST':
        form = PaiementForm(request.POST)
        if form.is_valid():
            paiement = form.save(commit=False)
            paiement.technicien = form.cleaned_data['technicien']
            paiement.save()
            Notification.objects.create(
                utilisateur=paiement.technicien,
                message=f"Nouveau paiement de {client.get_full_name()} pour {paiement.montant} XAF"
            )
            messages.success(request, "Paiement soumis avec succès !")
            return redirect('paiement')
    else:
        form = PaiementForm()
    
    paiements = Paiement.objects.filter(client=client)
    context = {
        'client': client,
        'form': form,
        'paiements': paiements,
    }
    return render(request, 'paiement.html', context)
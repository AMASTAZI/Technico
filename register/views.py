from django.shortcuts import get_object_or_404, render,redirect
from django.urls import reverse
from bd.models import Client,Utilisateur,Technicien,Specialite
from django.contrib.auth.hashers import make_password
from django.contrib.auth import  authenticate, logout
from django.contrib.auth import login as auth_login

# Create your views here.
def register(request):
    return render(request, 'inscription.html')

from django.http import JsonResponse
def login_view(request):
    return render(request, 'login.html')
# fonction de register
def inscription_request(request):

    if request.method == "POST":
        nom = request.POST['nom']
        prenom = request.POST["prenom"]
        email = request.POST['email']
        tel = request.POST['tel']
        ville = request.POST.get('ville')
        sexe = request.POST['sexe']
        password = request.POST['password']
        cpassword = request.POST['cpassword']
        if password != cpassword:
            return render(request, 'inscription.html', {'error': 'Les mots de passe ne correspondent pas.'})
        else:
            client = Client( 
                                username=nom, 
                                etatCompte='A', 
                                privilege='C', 
                                nom=nom,
                                prenom=prenom, 
                                email=email, 
                                tel=tel, 
                                ville=ville,  
                                sexe=sexe,
                                password=password, 
                                )
            client.set_password(password)
            client.save()
            print(client)
            return redirect('login')

    return render(request,'inscription.html')

#fonction d'inscription du technicien
def signup(request):
    return render(request, 'signup.html')
def inscription_technicien(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        tel = request.POST.get("tel")
        ville = request.POST.get("ville")
        sexe = request.POST.get("sexe")
        password_raw = request.POST.get("password")
        confirmation_password_raw = request.POST.get("confirm_password")
        if password_raw != confirmation_password_raw:
            return render(request, 'signup.html', {'error': 'Les mots de passe ne correspondent pas.'})
        password = make_password(password_raw)
        experience = request.POST.get("experience")
        specialite_id = request.POST.get("specialite")
        nouvelle_specialite = request.POST.get("nouvelle_specialite")
        image = request.FILES.get("image")

        # Vérifier si "Autre" a été choisi (majuscule ou minuscule)
        if specialite_id and specialite_id.lower() == "autre" and nouvelle_specialite and nouvelle_specialite.strip() != "":
            specialite, created = Specialite.objects.get_or_create(
                nom=nouvelle_specialite.strip()
            )
        else:
            try:
                specialite = Specialite.objects.get(id=specialite_id) if specialite_id and specialite_id.isdigit() else None
            except Specialite.DoesNotExist:
                specialite = None

        technicien = Technicien.objects.create(
            nom=nom,
            prenom=prenom,
            email=email,
            tel=tel,
            ville=ville,
            sexe=sexe,
            username=nom,
            password=password,
            experience=experience,
            specialite=specialite,
            image=image,
            privilege="T",
            etatCompte="A",
        )
        technicien.save()
        return redirect("login")

    else:
        specialites = Specialite.objects.all()
        return render(request, "signup.html", {"specialites": specialites})


#fontion de login
def login_request(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']
        print(email,password)
        try:
            user = authenticate(username=email, password=password)
            utilisateur = get_object_or_404(Utilisateur, email=email)
            if user is not None:
                auth_login(request, utilisateur)
                request.session["username"] = utilisateur.username 
                request.session["prenom"] = utilisateur.prenom
                request.session["nom"] = utilisateur.nom
                request.session["email"] = utilisateur.email
                request.session["privilege"] = utilisateur.privilege
                if utilisateur.privilege == "T" and utilisateur.etatCompte == "A":
                    return JsonResponse({'success': True, 'redirect_url': reverse('dash')})
                elif utilisateur.privilege == "C" and utilisateur.etatCompte == "A":
                    return JsonResponse({'success': True, 'redirect_url': reverse('home')})
                elif utilisateur.privilege == "AD" and utilisateur.etatCompte == "A":
                    return JsonResponse({'success': True, 'redirect_url': reverse('base')})
            else:
                return JsonResponse({'success': False, 'error': "Mot de passe ou email incorrect !"})
        except Exception:
            return JsonResponse({'success': False, 'error': "Utilisateur introuvable !"})
    return JsonResponse({'success': False, 'error': "Méthode non autorisée"})



#fonction de logout
def logout_request(request):
    logout(request)
    return redirect('login')
            
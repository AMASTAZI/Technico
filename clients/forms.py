from django import forms
from bd.models import Intervention, Paiement, Client, Technicien, Service

class InterventionForm(forms.ModelForm):
    class Meta:
        model = Intervention
        
        fields = ['description', 'service', 'technicien']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'service': forms.Select(),
            'technicien': forms.Select(),
        }

class ProfilForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['nom', 'prenom', 'email', 'tel', 'ville', 'image']
        widgets = {
            'nom': forms.TextInput(attrs={'required': True}),
            'prenom': forms.TextInput(attrs={'required': True}),
            'email': forms.EmailInput(attrs={'required': True}),
            'tel': forms.TextInput(),
            'ville': forms.TextInput(),
            'image': forms.FileInput(),
        }

class PaiementForm(forms.ModelForm):
    class Meta:
        model = Paiement
        fields = ['operateur', 'numero_tel', 'montant', 'technicien']
        widgets = {
            'operateur': forms.Select(choices=[('Orange Money', 'Orange Money'), ('MTN Money', 'MTN Money')]),
            'numero_tel': forms.TextInput(),
            'montant': forms.NumberInput(attrs={'step': '0.01'}),
            'technicien': forms.Select(),
        }
from django import forms
from .models import Groupe, Etudiant, Enseignant, Cours, Absence


class GroupeForm(forms.ModelForm):
    class Meta:
        model = Groupe
        fields = ['nom']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom du groupe'}),
        }


class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = ['nom', 'prenom', 'email', 'groupe']
        widgets = {
            'nom':    forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'email':  forms.EmailInput(attrs={'class': 'form-control'}),
            'groupe': forms.Select(attrs={'class': 'form-select'}),
        }


class EnseignantForm(forms.ModelForm):
    class Meta:
        model = Enseignant
        fields = ['nom', 'prenom', 'email']
        widgets = {
            'nom':    forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'email':  forms.EmailInput(attrs={'class': 'form-control'}),
        }


class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['titre', 'date', 'heure_debut', 'duree', 'enseignant', 'groupe']
        widgets = {
            'titre':      forms.TextInput(attrs={'class': 'form-control'}),
            'date':       forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'heure_debut': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'duree':      forms.NumberInput(attrs={'class': 'form-control'}),
            'enseignant': forms.Select(attrs={'class': 'form-select'}),
            'groupe':     forms.Select(attrs={'class': 'form-select'}),
        }


class AbsenceForm(forms.ModelForm):
    class Meta:
        model = Absence
        fields = ['etudiant', 'cours', 'justifie', 'justification']
        widgets = {
            'etudiant':      forms.Select(attrs={'class': 'form-select'}),
            'cours':         forms.Select(attrs={'class': 'form-select'}),
            'justifie':      forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'justification': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
from django import forms
from .models import Absence, Etudiant, Cours

class AbsenceForm(forms.ModelForm):
    class Meta:
        model = Absence
        fields = ['etudiant', 'cours', 'justifie', 'justification']
        widgets = {
            'justification': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Entrez la justification ici (facultatif si non justifié)...'
            }),
            'etudiant': forms.Select(attrs={'class': 'form-control'}),
            'cours': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'etudiant': 'Étudiant',
            'cours': 'Cours',
            'justifie': 'Absence justifiée ?',
            'justification': 'Justification',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Optimisation des listes déroulantes
        self.fields['etudiant'].queryset = Etudiant.objects.select_related('groupe').order_by('nom', 'prenom')
        self.fields['cours'].queryset = Cours.objects.select_related('enseignant', 'groupe').order_by('-date', 'titre')
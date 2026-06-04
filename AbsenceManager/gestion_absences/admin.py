from django.contrib import admin
from .models import Groupe, Etudiant, Enseignant, Cours, Absence

# ====================== GROUPES ======================
@admin.register(Groupe)
class GroupeAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    search_fields = ('nom',)


# ====================== ÉTUDIANTS ======================
@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'email', 'groupe')
    list_filter = ('groupe',)
    search_fields = ('nom', 'prenom', 'email')


# ====================== ENSEIGNANTS ======================
@admin.register(Enseignant)
class EnseignantAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'email')
    search_fields = ('nom', 'prenom', 'email')


# ====================== COURS ======================
@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    list_display = ('titre', 'date', 'duree', 'enseignant', 'groupe')   # heure_debut enlevé temporairement
    list_filter = ('date', 'groupe', 'enseignant')
    search_fields = ('titre',)


# ====================== ABSENCES ======================
@admin.register(Absence)
class AbsenceAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'cours', 'justifie', 'date_saisie')
    list_filter = ('justifie', 'cours__date', 'cours__groupe')
    search_fields = ('etudiant__nom', 'etudiant__prenom', 'cours__titre')
    readonly_fields = ('date_saisie',)




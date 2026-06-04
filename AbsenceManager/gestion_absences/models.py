from django.db import models
from django.utils import timezone

class Groupe(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Groupe"
        verbose_name_plural = "Groupes"


class Enseignant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    class Meta:
        verbose_name = "Enseignant"
        verbose_name_plural = "Enseignants"


class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    groupe = models.ForeignKey(Groupe, on_delete=models.CASCADE, related_name="etudiants")
    photo = models.ImageField(upload_to='photos_etudiants/', blank=True, null=True)

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.groupe.nom})"

    class Meta:
        verbose_name = "Étudiant"
        verbose_name_plural = "Étudiants"


class Cours(models.Model):
    titre = models.CharField(max_length=200)
    date = models.DateTimeField(default=timezone.now)
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE, related_name="cours")
    duree = models.IntegerField(default=60, help_text="Durée en minutes")
    groupe = models.ForeignKey(Groupe, on_delete=models.CASCADE, related_name="cours")

    def __str__(self):
        return f"{self.titre} - {self.date.strftime('%d/%m/%Y %H:%M')}"

    class Meta:
        verbose_name = "Cours"
        verbose_name_plural = "Cours"


class Absence(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE, related_name="absences")
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE, related_name="absences")
    justifie = models.BooleanField(default=False)
    justification = models.TextField(blank=True, null=True)
    date_saisie = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('etudiant', 'cours')  # Un étudiant ne peut pas avoir 2 absences pour le même cours
        verbose_name = "Absence"
        verbose_name_plural = "Absences"

    def __str__(self):
        return f"Absence de {self.etudiant} au cours {self.cours}"


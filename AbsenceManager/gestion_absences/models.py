from django.db import models

class Groupe(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom


class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    groupe = models.ForeignKey(Groupe, on_delete=models.SET_NULL, null=True, blank=True)
    photo = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Enseignant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"


class Cours(models.Model):
    titre = models.CharField(max_length=200)
    date = models.DateField()
    heure_debut = models.TimeField()
    duree = models.IntegerField(help_text="Durée en minutes")
    enseignant = models.ForeignKey(Enseignant, on_delete=models.CASCADE)
    groupe = models.ForeignKey(Groupe, on_delete=models.CASCADE)

    class Meta:                          # ← ajouter ceci
        verbose_name = "Cours"
        verbose_name_plural = "Cours"

    def __str__(self):
        return f"{self.titre} - {self.date}"

class Absence(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE)
    cours = models.ForeignKey(Cours, on_delete=models.CASCADE)
    justifie = models.BooleanField(default=False)
    justification = models.TextField(blank=True, null=True)
    date_saisie = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('etudiant', 'cours')
        verbose_name = "Absence"
        verbose_name_plural = "Absences"

    def __str__(self):
        return f"{self.etudiant} absent à {self.cours}"
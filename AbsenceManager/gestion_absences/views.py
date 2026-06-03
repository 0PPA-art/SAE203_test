from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Groupe, Etudiant, Enseignant, Cours, Absence
from .forms import GroupeForm, EtudiantForm, EnseignantForm, CoursForm, AbsenceForm

def home(request):
    context = {
        'nb_groupes': Groupe.objects.count(),
        'nb_etudiants': Etudiant.objects.count(),
        'nb_enseignants': Enseignant.objects.count(),
        'nb_cours': Cours.objects.count(),
        'nb_absences': Absence.objects.count(),
        'absences_recentes': Absence.objects.select_related('etudiant','cours').order_by('-date_saisie')[:5],
    }
    return render(request, 'home.html', context)

# ── GROUPES ──────────────────────────────────────────────
def groupe_list(request):
    groupes = Groupe.objects.all()
    return render(request, 'groupes/list.html', {'groupes': groupes})

def groupe_create(request):
    form = GroupeForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Groupe créé avec succès.")
        return redirect('groupe_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Nouveau groupe'})

def groupe_update(request, pk):
    groupe = get_object_or_404(Groupe, pk=pk)
    form = GroupeForm(request.POST or None, instance=groupe)
    if form.is_valid():
        form.save()
        messages.success(request, "Groupe modifié.")
        return redirect('groupe_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Modifier le groupe'})

def groupe_delete(request, pk):
    groupe = get_object_or_404(Groupe, pk=pk)
    if request.method == 'POST':
        groupe.delete()
        messages.success(request, "Groupe supprimé.")
        return redirect('groupe_list')
    return render(request, 'confirm_delete.html', {'objet': groupe, 'titre': 'Supprimer le groupe'})

# ── ÉTUDIANTS ────────────────────────────────────────────
def etudiant_list(request):
    etudiants = Etudiant.objects.select_related('groupe').all()
    groupes = Groupe.objects.all()
    groupe_id = request.GET.get('groupe')
    if groupe_id:
        etudiants = etudiants.filter(groupe_id=groupe_id)
    return render(request, 'etudiants/list.html', {'etudiants': etudiants, 'groupes': groupes})

def etudiant_create(request):
    form = EtudiantForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Étudiant ajouté.")
        return redirect('etudiant_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Nouvel étudiant'})

def etudiant_update(request, pk):
    etudiant = get_object_or_404(Etudiant, pk=pk)
    form = EtudiantForm(request.POST or None, instance=etudiant)
    if form.is_valid():
        form.save()
        messages.success(request, "Étudiant modifié.")
        return redirect('etudiant_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Modifier l\'étudiant'})

def etudiant_delete(request, pk):
    etudiant = get_object_or_404(Etudiant, pk=pk)
    if request.method == 'POST':
        etudiant.delete()
        messages.success(request, "Étudiant supprimé.")
        return redirect('etudiant_list')
    return render(request, 'confirm_delete.html', {'objet': etudiant, 'titre': 'Supprimer l\'étudiant'})

# ── ENSEIGNANTS ──────────────────────────────────────────
def enseignant_list(request):
    enseignants = Enseignant.objects.all()
    return render(request, 'enseignants/list.html', {'enseignants': enseignants})

def enseignant_create(request):
    form = EnseignantForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Enseignant ajouté.")
        return redirect('enseignant_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Nouvel enseignant'})

def enseignant_update(request, pk):
    enseignant = get_object_or_404(Enseignant, pk=pk)
    form = EnseignantForm(request.POST or None, instance=enseignant)
    if form.is_valid():
        form.save()
        messages.success(request, "Enseignant modifié.")
        return redirect('enseignant_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Modifier l\'enseignant'})

def enseignant_delete(request, pk):
    enseignant = get_object_or_404(Enseignant, pk=pk)
    if request.method == 'POST':
        enseignant.delete()
        messages.success(request, "Enseignant supprimé.")
        return redirect('enseignant_list')
    return render(request, 'confirm_delete.html', {'objet': enseignant, 'titre': 'Supprimer l\'enseignant'})

# ── COURS ────────────────────────────────────────────────
def cours_list(request):
    cours = Cours.objects.select_related('enseignant', 'groupe').all()
    return render(request, 'cours/list.html', {'cours': cours})

def cours_create(request):
    form = CoursForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Cours créé.")
        return redirect('cours_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Nouveau cours'})

def cours_update(request, pk):
    cours = get_object_or_404(Cours, pk=pk)
    form = CoursForm(request.POST or None, instance=cours)
    if form.is_valid():
        form.save()
        messages.success(request, "Cours modifié.")
        return redirect('cours_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Modifier le cours'})

def cours_delete(request, pk):
    cours = get_object_or_404(Cours, pk=pk)
    if request.method == 'POST':
        cours.delete()
        messages.success(request, "Cours supprimé.")
        return redirect('cours_list')
    return render(request, 'confirm_delete.html', {'objet': cours, 'titre': 'Supprimer le cours'})

# ── ABSENCES ─────────────────────────────────────────────
def absence_list(request):
    absences = Absence.objects.select_related('etudiant', 'cours').all()
    cours_list_filter = Cours.objects.all()
    cours_id = request.GET.get('cours')
    statut = request.GET.get('statut')
    if cours_id:
        absences = absences.filter(cours_id=cours_id)
    if statut == 'j':
        absences = absences.filter(justifie=True)
    elif statut == 'nj':
        absences = absences.filter(justifie=False)
    return render(request, 'absences/list.html', {
        'absences': absences,
        'cours_list': cours_list_filter,
    })

def absence_create(request):
    form = AbsenceForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Absence enregistrée.")
        return redirect('absence_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Saisir une absence'})

def absence_update(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    form = AbsenceForm(request.POST or None, instance=absence)
    if form.is_valid():
        form.save()
        messages.success(request, "Absence modifiée.")
        return redirect('absence_list')
    return render(request, 'form.html', {'form': form, 'titre': 'Modifier l\'absence'})

def absence_delete(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    if request.method == 'POST':
        absence.delete()
        messages.success(request, "Absence supprimée.")
        return redirect('absence_list')
    return render(request, 'confirm_delete.html', {'objet': absence, 'titre': 'Supprimer l\'absence'})

def absence_valider(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    if request.method == 'POST':
        justification = request.POST.get('justification', '')
        absence.justifie = True
        absence.justification = justification
        absence.save()
        messages.success(request, "Absence validée avec justificatif.")
        return redirect('absence_list')
    return render(request, 'absences/valider.html', {'absence': absence})

# ── RAPPORTS ─────────────────────────────────────────────
def rapport_cours(request, pk):
    cours = get_object_or_404(Cours, pk=pk)
    etudiants = Etudiant.objects.filter(groupe=cours.groupe)
    absences = Absence.objects.filter(cours=cours).select_related('etudiant')
    absents_ids = [a.etudiant.id for a in absences]
    return render(request, 'rapports/cours.html', {
        'cours': cours,
        'etudiants': etudiants,
        'absences': absences,
        'absents_ids': absents_ids,
    })

def rapport_etudiant(request, pk):
    etudiant = get_object_or_404(Etudiant, pk=pk)
    absences = Absence.objects.filter(etudiant=etudiant).select_related('cours')
    total = absences.count()
    justifiees = absences.filter(justifie=True).count()
    non_justifiees = absences.filter(justifie=False).count()
    return render(request, 'rapports/etudiant.html', {
        'etudiant': etudiant,
        'absences': absences,
        'total': total,
        'justifiees': justifiees,
        'non_justifiees': non_justifiees,
    })

# ── IMPORT ───────────────────────────────────────────────
def import_absences(request):
    cours_list_all = Cours.objects.all()
    resultats = None
    if request.method == 'POST':
        cours_id = request.POST.get('cours_id')
        fichier = request.FILES.get('fichier')
        cours = get_object_or_404(Cours, pk=cours_id)
        if fichier:
            resultats = {'ajoutes': 0, 'ignores': 0, 'erreurs': []}
            lines = fichier.read().decode('utf-8').splitlines()
            for i, line in enumerate(lines[1:], start=2):
                parts = line.strip().split(',')
                if len(parts) < 2:
                    resultats['erreurs'].append(f"Ligne {i} : format invalide")
                    continue
                email = parts[0].strip()
                justifie = parts[1].strip() == '1'
                justification = parts[2].strip() if len(parts) > 2 else ''
                try:
                    etudiant = Etudiant.objects.get(email=email, groupe=cours.groupe)
                    _, created = Absence.objects.get_or_create(
                        etudiant=etudiant, cours=cours,
                        defaults={'justifie': justifie, 'justification': justification}
                    )
                    if created:
                        resultats['ajoutes'] += 1
                    else:
                        resultats['ignores'] += 1
                except Etudiant.DoesNotExist:
                    resultats['erreurs'].append(f"Ligne {i} : email inconnu '{email}'")
    return render(request, 'import/import.html', {
        'cours_list': cours_list_all,
        'resultats': resultats,
    })

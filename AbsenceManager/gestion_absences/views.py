from django.shortcuts import render, redirect, get_object_or_404
from .models import Absence
from .forms import AbsenceForm

def home(request):
    return render(request, 'home.html')

def liste_absences(request):
    absences = Absence.objects.select_related('etudiant', 'cours__groupe', 'cours__enseignant')
    return render(request, 'absences/liste.html', {'absences': absences})

def creer_absence(request):
    if request.method == 'POST':
        form = AbsenceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_absences')
    else:
        form = AbsenceForm()
    return render(request, 'absences/form.html', {'form': form, 'title': 'Nouvelle Absence'})

def modifier_absence(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    if request.method == 'POST':
        form = AbsenceForm(request.POST, instance=absence)
        if form.is_valid():
            form.save()
            return redirect('liste_absences')
    else:
        form = AbsenceForm(instance=absence)
    return render(request, 'absences/form.html', {'form': form, 'title': 'Modifier Absence'})

def supprimer_absence(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    if request.method == 'POST':
        absence.delete()
        return redirect('liste_absences')
    return render(request, 'absences/confirmer_suppression.html', {'absence': absence})
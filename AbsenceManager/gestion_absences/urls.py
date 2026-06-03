from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Groupes
    path('groupes/', views.groupe_list, name='groupe_list'),
    path('groupes/nouveau/', views.groupe_create, name='groupe_create'),
    path('groupes/<int:pk>/modifier/', views.groupe_update, name='groupe_update'),
    path('groupes/<int:pk>/supprimer/', views.groupe_delete, name='groupe_delete'),

    # Étudiants
    path('etudiants/', views.etudiant_list, name='etudiant_list'),
    path('etudiants/nouveau/', views.etudiant_create, name='etudiant_create'),
    path('etudiants/<int:pk>/modifier/', views.etudiant_update, name='etudiant_update'),
    path('etudiants/<int:pk>/supprimer/', views.etudiant_delete, name='etudiant_delete'),

    # Enseignants
    path('enseignants/', views.enseignant_list, name='enseignant_list'),
    path('enseignants/nouveau/', views.enseignant_create, name='enseignant_create'),
    path('enseignants/<int:pk>/modifier/', views.enseignant_update, name='enseignant_update'),
    path('enseignants/<int:pk>/supprimer/', views.enseignant_delete, name='enseignant_delete'),

    # Cours
    path('cours/', views.cours_list, name='cours_list'),
    path('cours/nouveau/', views.cours_create, name='cours_create'),
    path('cours/<int:pk>/modifier/', views.cours_update, name='cours_update'),
    path('cours/<int:pk>/supprimer/', views.cours_delete, name='cours_delete'),

    # Absences
    path('absences/', views.absence_list, name='absence_list'),
    path('absences/nouveau/', views.absence_create, name='absence_create'),
    path('absences/<int:pk>/modifier/', views.absence_update, name='absence_update'),
    path('absences/<int:pk>/supprimer/', views.absence_delete, name='absence_delete'),
    path('absences/<int:pk>/valider/', views.absence_valider, name='absence_valider'),

    # Rapports
    path('rapports/cours/<int:pk>/', views.rapport_cours, name='rapport_cours'),
    path('rapports/etudiant/<int:pk>/', views.rapport_etudiant, name='rapport_etudiant'),

    # Import
    path('import/', views.import_absences, name='import_absences'),
]
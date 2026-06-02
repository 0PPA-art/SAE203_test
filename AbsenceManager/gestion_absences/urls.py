from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # CRUD Absences
    path('absences/', views.liste_absences, name='liste_absences'),
    path('absences/creer/', views.creer_absence, name='creer_absence'),
    path('absences/<int:pk>/modifier/', views.modifier_absence, name='modifier_absence'),
    path('absences/<int:pk>/supprimer/', views.supprimer_absence, name='supprimer_absence'),
]
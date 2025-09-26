from django.urls import path
from django.views.generic import RedirectView
from . import views


urlpatterns = [
    path('', views.home, name="home"),
    path('dossier/', views.dossier_form, name="dossier_form"),
    path('dossier/submit/step1/', views.submit_step1, name="submit_step1"),
    path('dossier/submit/step2/', views.submit_step2, name="submit_step2"),
    path('dossier/submit/step3/', views.submit_step3, name="submit_step3"),
    path('dossier/submit/documents/', views.upload_documents, name="upload_documents"),
    path('dossier/submit/step5/', views.submit_step5, name="submit_step5"),
    path('galarie/', views.galarie, name="galarie"),
    path('contacter/', views.contacter, name="contacter"),
    path('log/', views.log, name="log"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('dachboard/', RedirectView.as_view(url='/dashboard/', permanent=False)),
    path('gestion_du_demende/', views.gestion_du_demende, name="gestion_du_demende"),
   path('details_demande/<int:demande_id>/', views.details_demande, name='details_demande'),
    path('g_medecins/', views.g_medecins, name="g_medecins"),
  path('medecin/<int:pk>/', views.details_medecin, name='details_medecin'),
    path('medecin/<int:pk>/delete/', views.delete_medecin, name='delete_medecin'),
        path('update_status/<int:pk>/', views.update_dossier_status, name='update_dossier_status'),
        path('parametre/', views.parametre, name="parametre"),
        path('delete_account/', views.delete_account, name="delete_account"),
     
]
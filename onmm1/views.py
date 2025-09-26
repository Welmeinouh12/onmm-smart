from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Dossier, Education, Experience, Document
from django.core.files.storage import FileSystemStorage
import json
import os
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.views.generic import RedirectView



@login_required
def delete_account(request):
    if request.method == 'POST':
        user = request.user
        user.delete()
        return redirect('home')  # ou ta page d'accueil
    return redirect('parametre')  # ou ta page paramètres

def home(request):
    return render(request, 'home.html')
def galarie(request):
    return render(request, 'galarie.html')
def contacter(request):
    return render(request, 'contacter.html')
def log(request):
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return HttpResponse("Identifiants invalides. Veuillez réessayer.")
        
    

    return render(request, 'log.html')
def dossier_form(request):
    return render(request, 'formulaire.html')

def dossier_form(request):
    return render(request, 'formulaire.html')

@csrf_exempt
def submit_step1(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        dossier = Dossier.objects.create(
            sexe=data.get('sexe'),
            nationalite=data.get('nationalite', 'Mauritanie'),
            nni=data.get('nni'),
            phone=data.get('phone'),
            nom_prenom=data.get('nom_prenom'),
            email=data.get('email'),
            date_naissance=data.get('date_naissance'),
            adresse=data.get('adresse')
        )
        return JsonResponse({'status': 'success', 'dossier_id': dossier.id})
    return JsonResponse({'status': 'error', 'message': 'Méthode non autorisée'}, status=405)

@csrf_exempt
def submit_step2(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        dossier_id = data.get('dossier_id')
        dossier = Dossier.objects.get(id=dossier_id)
        Education.objects.create(
            dossier=dossier,
            specialite=data.get('specialite'),
            sous_specialite=data.get('sous_specialite', ''),
            diplome=data.get('diplome'),
            annee_obtention=data.get('annee_obtention'),
            pays=data.get('pays'),
            ville=data.get('ville'),
            etablissement=data.get('etablissement')
        )
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error', 'message': 'Méthode non autorisée'}, status=405)

@csrf_exempt
def submit_step3(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        dossier_id = data.get('dossier_id')
        dossier = Dossier.objects.get(id=dossier_id)
        Experience.objects.create(
            dossier=dossier,
            poste=data.get('poste'),
            etablissement=data.get('etablissement'),
            date_debut=data.get('date_debut'),
            date_fin=data.get('date_fin') if data.get('date_fin') else None,
            poste_actuel=data.get('poste_actuel', False),
            pays=data.get('pays'),
            ville=data.get('ville'),
            description=data.get('description')
        )
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error', 'message': 'Méthode non autorisée'}, status=405)

@csrf_exempt
def upload_documents(request):
    if request.method == 'POST':
        dossier_id = request.POST.get('dossier_id')
        type_document = request.POST.get('type_document')
        dossier = Dossier.objects.get(id=dossier_id)
        for file in request.FILES.getlist('files'):
            Document.objects.create(
                dossier=dossier,
                type_document=type_document,
                fichier=file
            )
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error', 'message': 'Méthode non autorisée'}, status=405)

@csrf_exempt
def submit_step5(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        dossier_id = data.get('dossier_id')
        # Update dossier status or perform final actions
        dossier = Dossier.objects.get(id=dossier_id)
        # Example: Mark dossier as complete
        dossier.complete = True  # Add a 'complete' field to Dossier model if needed
        dossier.save()
        return JsonResponse({'status': 'success', 'message': 'Dossier soumis avec succès'})
    return JsonResponse({'status': 'error', 'message': 'Méthode non autorisée'}, status=405)

    # dashboard
@login_required
def dashboard(request):
    total_demandes = Dossier.objects.count()
    en_attente = Dossier.objects.filter(statut='En attente').count()
    annulees = Dossier.objects.filter(statut='Annulée').count()
    terminees = Dossier.objects.filter(statut='Terminée').count()
    demandes = Dossier.objects.order_by('-created_at')[:10]
    context = {
        'total_demandes': total_demandes,
        'en_attente': en_attente,
        'annulees': annulees,
        'terminees': terminees,
        'demandes': demandes,
    }
    return render(request, 'dashboard.html', context)
def gestion_du_demende(request):
    from django.core.paginator import Paginator
    status_map = {
        'en_attente': 'En attente',
        'en_cours': 'En attente',
        'terminee': 'Terminée',
        'annulee': 'Annulée',
    }
    demandes_qs = Dossier.objects.all().order_by('-created_at')
    search = request.GET.get('search')
    if search:
        demandes_qs = demandes_qs.filter(id__icontains=search)
    status_filter = request.GET.get('status')
    if status_filter and status_filter != 'all':
        mapped = status_map.get(status_filter)
        if mapped:
            demandes_qs = demandes_qs.filter(statut=mapped)
    paginator = Paginator(demandes_qs, 10)
    page_number = request.GET.get('page')
    demandes = paginator.get_page(page_number)
    return render(request, 'gestion_du_demende.html', {'demandes': demandes})
def details_demande(request, demande_id):
    from django.shortcuts import get_object_or_404
    demande = get_object_or_404(Dossier, id=demande_id)
    return render(request, 'details_demande.html', {'demande': demande})
def g_medecins(request):
    from django.core.paginator import Paginator
    from django.utils import timezone
    doctors_qs = Dossier.objects.all().order_by('-created_at')
    search = request.GET.get('search')
    if search:
        doctors_qs = doctors_qs.filter(nni__icontains=search)
    status_filter = request.GET.get('status')
    status_map = {
        'pending': 'En attente',
        'approved': 'Terminée',
        'rejected': 'Annulée',
    }
    if status_filter and status_filter != 'all':
        mapped = status_map.get(status_filter)
        if mapped:
            doctors_qs = doctors_qs.filter(statut=mapped)
    month = request.GET.get('month')
    year = request.GET.get('year')
    admitted_only = request.GET.get('admis') == '1'
    if admitted_only:
        doctors_qs = doctors_qs.filter(statut='Terminée')
    if year and year.isdigit():
        doctors_qs = doctors_qs.filter(created_at__year=int(year))
    if month and month.isdigit():
        doctors_qs = doctors_qs.filter(created_at__month=int(month))
    paginator = Paginator(doctors_qs, 10)
    page_number = request.GET.get('page')
    doctors = paginator.get_page(page_number)
    current_year = timezone.now().year
    months = list(range(1, 13))
    return render(request, 'g_medecins.html', {'doctors': doctors, 'current_year': current_year, 'months': months})

@csrf_exempt
def update_dossier_status(request, pk):
    if request.method == 'POST':
        try:
            statut = request.POST.get('statut')
            if not statut and request.body:
                data = json.loads(request.body.decode('utf-8'))
                statut = data.get('statut')
            if statut not in ['En attente', 'Annulée', 'Terminée']:
                return JsonResponse({'success': False, 'message': 'Statut invalide'}, status=400)
            dossier = Dossier.objects.get(pk=pk)
            dossier.statut = statut
            dossier.save()
            return JsonResponse({'success': True})
        except Dossier.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Dossier introuvable'}, status=404)
        except Exception as exc:
            return JsonResponse({'success': False, 'message': str(exc)}, status=500)
    return JsonResponse({'success': False, 'message': 'Méthode non autorisée'}, status=405)
def details_medecin(request, pk):
    dossier = get_object_or_404(Dossier, pk=pk)
    educations = dossier.educations.all()
    experiences = dossier.experiences.all()
    documents = dossier.documents.all()
    context = {
        'medecin': dossier,
        'educations': educations,
        'experiences': experiences,
        'documents': documents,
    }
   
    return render(request, 'details_medecin.html',{'context':context} )


@csrf_exempt
def delete_medecin(request, pk):
    medecin = get_object_or_404(Dossier, pk=pk)
    if request.method == 'POST':
        medecin.delete()
        return redirect('g_medecins')
    # Optionnel : afficher une page de confirmation
    return render(request, 'confirm_delete.html', {'medecin': medecin})
def parametre(request):
    return render(request, 'parametre.html')

from django.db import models

class Dossier(models.Model):
    sexe = models.CharField(max_length=10, choices=[('Homme', 'Homme'), ('Femme', 'Femme')])
    nationalite = models.CharField(max_length=100, default='Mauritanie')
    nni = models.CharField(max_length=10, unique=True)
    phone = models.CharField(max_length=12)  # E.g., "+22212345678"
    nom_prenom = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    date_naissance = models.DateField()
    adresse = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    titre = models.CharField(max_length=200, default='Demande')
    statut = models.CharField(
        max_length=20,
        choices=[('En attente', 'En attente'), ('Annulée', 'Annulée'), ('Terminée', 'Terminée')],
        default='En attente'
    )

    def __str__(self):
        return f"{self.nom_prenom} - {self.nni}"

class Education(models.Model):
    dossier = models.ForeignKey(Dossier, on_delete=models.CASCADE, related_name='educations')
    specialite = models.CharField(max_length=100)
    sous_specialite = models.CharField(max_length=100, blank=True)
    diplome = models.CharField(max_length=200)
    annee_obtention = models.DateField()
    pays = models.CharField(max_length=100)
    ville = models.CharField(max_length=100)
    etablissement = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.specialite} - {self.dossier.nom_prenom}"

class Experience(models.Model):
    dossier = models.ForeignKey(Dossier, on_delete=models.CASCADE, related_name='experiences')
    poste = models.CharField(max_length=200)
    etablissement = models.CharField(max_length=200)
    date_debut = models.DateField()
    date_fin = models.DateField(null=True, blank=True)
    poste_actuel = models.BooleanField(default=False)
    pays = models.CharField(max_length=100)
    ville = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"{self.poste} - {self.dossier.nom_prenom}"

class Document(models.Model):
    dossier = models.ForeignKey(Dossier, on_delete=models.CASCADE, related_name='documents')
    type_document = models.CharField(
        max_length=50,
        choices=[
            ('diplome', 'Diplôme universitaire'),
            ('certificat', 'Certificat de spécialisation'),
            ('autre', 'Autre document')
        ]
    )
    fichier = models.FileField(upload_to='documents/%Y/%m/%d/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type_document} - {self.dossier.nom_prenom}"

 
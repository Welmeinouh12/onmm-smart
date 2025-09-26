from django import forms
from .models import Dossier, Education, Experience, Document

class DossierForm(forms.ModelForm):
    class Meta:
        model = Dossier
        fields = ['nom', 'prenom', 'email', 'telephone', 'consentement']

class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        exclude = ['dossier']

class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        exclude = ['dossier']

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['file']
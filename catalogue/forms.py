from datetime import date
from django import forms
from .models import Ressource, Categorie


class RessourceForm(forms.ModelForm):

    class Meta:
        model = Ressource

        fields = [
            "titre",
            "type_ressource",
            "isbn",
            "resume",
            "annee",
            "disponible",
            "categorie",
            "auteurs",
        ]

        widgets = {
            "resume": forms.Textarea(attrs={"rows": 4}),
            "auteurs": forms.CheckboxSelectMultiple,
        }

        help_texts = {
            "isbn": "10 ou 13 chiffres, tirets autorisés. Obligatoire pour un livre.",
        }

    def clean_titre(self):
        titre = self.cleaned_data["titre"].strip()

        if len(titre) < 3:
            raise forms.ValidationError(
                "Le titre doit contenir au moins 3 caractères."
            )

        return titre

    def clean_annee(self):
        annee = self.cleaned_data["annee"]

        if annee is not None and annee > date.today().year:
            raise forms.ValidationError(
                "L'année ne peut pas être dans le futur."
            )

        return annee

    def clean_isbn(self):
        isbn = self.cleaned_data["isbn"].replace("-", "").replace(" ", "")

        if isbn and (not isbn.isdigit() or len(isbn) not in (10, 13)):
            raise forms.ValidationError(
                "L'ISBN doit contenir 10 ou 13 chiffres."
            )

        return isbn
    
    def clean(self):

        donnees = super().clean()

        type_ressource = donnees.get("type_ressource")
        isbn = donnees.get("isbn")

        if type_ressource == "livre" and isbn == "":

            self.add_error(
                "isbn",
                "L'ISBN est obligatoire pour un livre."
            )

        return donnees


class CategorieForm(forms.ModelForm):

    class Meta:
        model = Categorie

        fields = ["nom", "description"]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }
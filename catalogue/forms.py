from datetime import date
from django import forms
from .models import Ressource, Categorie


def isbn_valide(isbn):

    if not isbn.isascii() or not isbn.isdigit():
        return False

    if len(isbn) == 13:

        somme = 0

        for i, chiffre in enumerate(isbn):

            if i % 2 == 0:
                somme += int(chiffre)
            else:
                somme += int(chiffre) * 3

        return somme % 10 == 0

    elif len(isbn) == 10:

        somme = 0

        for i, chiffre in enumerate(isbn):

            somme += int(chiffre) * (10 - i)

        return somme % 11 == 0

    return False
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

        isbn = self.cleaned_data["isbn"]

        isbn = isbn.replace("-", "").replace(" ", "")

        if not isbn:
            return isbn

        if not isbn.isascii() or not isbn.isdigit() or len(isbn) not in (10, 13):

            raise forms.ValidationError(
                "L'ISBN doit contenir 10 ou 13 chiffres."
            )

        if not isbn_valide(isbn):

            raise forms.ValidationError(
                "ISBN invalide : clé de contrôle incorrecte."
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
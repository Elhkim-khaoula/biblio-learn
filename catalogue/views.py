from django.shortcuts import get_object_or_404, render
from .models import Ressource, Categorie, Auteur
from django.db.models import Count


def liste(request):
    ressources = Ressource.objects.select_related("categorie")
    return render(request, "catalogue/liste.html", {"ressources": ressources})

def detail(request, pk):
    ressource = get_object_or_404(Ressource, pk=pk)
    return render(request, "catalogue/detail.html", {"ressource": ressource})

def categories(request):
    categories = Categorie.objects.all()
    return render(request, "catalogue/categories.html", {
        "categories": categories
    })

def par_categorie(request, pk):
    categorie = get_object_or_404(Categorie, pk=pk)
    ressources = categorie.ressources.select_related("categorie")

    return render(request, "catalogue/liste.html", {
        "ressources": ressources,
        "categorie": categorie,
        "q": ""
    })

def par_auteur(request, pk):
    auteur = get_object_or_404(Auteur, pk=pk)
    ressources = auteur.ressources.select_related("categorie")
    return render(
        request,
        "catalogue/liste.html",
        {"ressources": ressources, "auteur": auteur},
)
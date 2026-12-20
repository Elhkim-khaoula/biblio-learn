from django.urls import path
from . import views


app_name = "catalogue"

urlpatterns = [
    path("", views.liste, name="liste"),
    path("<int:pk>/", views.detail, name="detail"),

    path("categories/", views.categories, name="categories"),
    path("categorie/<int:pk>/", views.par_categorie, name="par_categorie"),

    path("auteur/<int:pk>/", views.par_auteur, name="par_auteur"),

    path("auteurs/", views.auteurs, name="auteurs"),

    path("nouvelle/", views.creer, name="creer"),
    path("<int:pk>/modifier/", views.modifier, name="modifier"),
    path("<int:pk>/supprimer/", views.supprimer, name="supprimer"),


    path("categories/nouvelle/", views.categorie_creer, name="categorie_creer"),
]
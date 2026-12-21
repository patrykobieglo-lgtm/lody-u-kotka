from django.contrib import admin
from django.urls import path
from core import views


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.home, name="home"),

    path("logowanie/", views.LogowaniePracownikaView.as_view(), name="logowanie"),
    path("wyloguj/", views.WylogowaniePracownikaView.as_view(), name="wyloguj"),

    path("panel-pracownika/", views.panel_pracownika, name="panel_pracownika"),

    path("magazyn/", views.magazyn, name="magazyn"),
    path("grafiki/", views.grafiki, name="grafiki"),
    path("pracownicy/", views.pracownicy, name="pracownicy"),
    path("ustawienia/", views.ustawienia, name="ustawienia"),
]

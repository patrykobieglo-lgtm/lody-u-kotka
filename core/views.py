
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib import messages
from django.urls import reverse_lazy
from django import forms
from django.db import transaction

from .models import (
    Lokalizacja,
    StanMagazynowy,
    Produkt,
    Zapotrzebowanie,
    PozycjaZapotrzebowania,
    ProfilPracownika,
)


def home(request):
    return render(request, "core/home.html")


class LogowaniePracownikaView(LoginView):
    template_name = "core/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        if self.request.user.is_staff:
            return reverse_lazy("admin:index")

        return reverse_lazy("panel_pracownika")


class WylogowaniePracownikaView(LogoutView):
    next_page = reverse_lazy("logowanie")


@login_required(login_url="/logowanie/")
def panel_pracownika(request):
    user = request.user

    if user.is_staff:
        return redirect("admin:index")

    try:
        profil = user.profil_pracownika
    except ProfilPracownika.DoesNotExist:
        messages.error(
            request,
            "Twoje konto nie ma przypisanego profilu pracownika."
        )
        return redirect("logowanie")

    if not profil.lokalizacja or profil.lokalizacja.typ != "PUNKT":
        messages.error(
            request,
            "Twoje konto nie ma przypisanego punktu sprzedaży."
        )
        return redirect("logowanie")

    produkty = Produkt.objects.filter(aktywny=True).order_by("nazwa")

    if request.method == "POST":
        data_dostawy_raw = request.POST.get("data_dostawy", "")

        try:
            data_dostawy = forms.DateField(
                input_formats=["%Y-%m-%d"]
            ).clean(data_dostawy_raw)
        except forms.ValidationError:
            messages.error(request, "Wybierz prawidłową datę dostawy.")
            return redirect("panel_pracownika")

        pozycje = []

        for produkt in produkty:
            ilosc_raw = request.POST.get(
                f"ilosc_{produkt.id}",
                "0"
            ).strip()

            if not ilosc_raw:
                ilosc_raw = "0"

            try:
                ilosc = int(ilosc_raw)
            except ValueError:
                messages.error(
                    request,
                    f"Nieprawidłowa ilość dla produktu: {produkt.nazwa}."
                )
                return redirect("panel_pracownika")

            if ilosc < 0:
                messages.error(
                    request,
                    f"Ilość produktu {produkt.nazwa} nie może być ujemna."
                )
                return redirect("panel_pracownika")

            if ilosc > 0:
                pozycje.append((produkt, ilosc))

        if not pozycje:
            messages.error(
                request,
                "Wpisz ilość większą od zera przynajmniej przy jednym produkcie."
            )
            return redirect("panel_pracownika")

        with transaction.atomic():
            zapotrzebowanie = Zapotrzebowanie.objects.create(
                punkt=profil.lokalizacja,
                data_dostawy=data_dostawy,
                status="NOWE",
                utworzyl=user,
            )

            PozycjaZapotrzebowania.objects.bulk_create([
                PozycjaZapotrzebowania(
                    zapotrzebowanie=zapotrzebowanie,
                    produkt=produkt,
                    ilosc=ilosc,
                )
                for produkt, ilosc in pozycje
            ])

        messages.success(
            request,
            "Zapotrzebowanie zostało wysłane do administratora."
        )
        return redirect("panel_pracownika")

    stany = StanMagazynowy.objects.filter(
        lokalizacja=profil.lokalizacja,
        produkt__aktywny=True
    ).select_related("produkt")

    stany_po_produkcie = {
        stan.produkt_id: stan.ilosc
        for stan in stany
    }

    lista_produktow = [
        {
            "produkt": produkt,
            "stan": stany_po_produkcie.get(produkt.id, 0),
        }
        for produkt in produkty
    ]

    return render(request, "core/panel_pracownika.html", {
        "profil": profil,
        "lista_produktow": lista_produktow,
    })


def magazyn(request):
    lokalizacje = Lokalizacja.objects.prefetch_related(
        "stany__produkt"
    ).all()

    return render(request, "core/magazyn.html", {
        "lokalizacje": lokalizacje,
    })


def grafiki(request):
    return render(request, "core/modul.html", {
        "tytul": "Grafiki pracy",
        "opis": "Planowanie czasu pracy i zatwierdzanie grafików.",
        "ikona": "📅",
    })


def pracownicy(request):
    return render(request, "core/modul.html", {
        "tytul": "Pracownicy",
        "opis": "Zarządzanie personelem i przypisaniem do punktów.",
        "ikona": "👥",
    })


def ustawienia(request):
    return render(request, "core/modul.html", {
        "tytul": "Ustawienia",
        "opis": "Konfiguracja systemu Lody u Kotka.",
        "ikona": "⚙️",
    })

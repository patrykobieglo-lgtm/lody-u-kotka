
from django.shortcuts import render
from .models import Lokalizacja


def home(request):
    return render(request, 'core/home.html')


def magazyn(request):
    lokalizacje = Lokalizacja.objects.prefetch_related(
        'stany__produkt'
    ).all()

    return render(request, 'core/magazyn.html', {
        'lokalizacje': lokalizacje,
    })


def grafiki(request):
    return render(request, 'core/modul.html', {
        'tytul': 'Grafiki pracy',
        'opis': 'Planowanie czasu pracy i zatwierdzanie grafików.',
        'ikona': '📅',
    })


def pracownicy(request):
    return render(request, 'core/modul.html', {
        'tytul': 'Pracownicy',
        'opis': 'Zarządzanie personelem i przypisaniem do punktów.',
        'ikona': '👥',
    })


def ustawienia(request):
    return render(request, 'core/modul.html', {
        'tytul': 'Ustawienia',
        'opis': 'Konfiguracja systemu Lody u Kotka.',
        'ikona': '⚙️',
    })

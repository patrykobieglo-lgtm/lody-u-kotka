
from django.contrib import admin
from .models import Produkt, Lokalizacja, StanMagazynowy, Zapotrzebowanie


@admin.register(Produkt)
class ProduktAdmin(admin.ModelAdmin):
    list_display = ("nazwa", "aktywny", "data_dodania")
    list_filter = ("aktywny",)
    search_fields = ("nazwa",)


@admin.register(Lokalizacja)
class LokalizacjaAdmin(admin.ModelAdmin):
    list_display = ("nazwa", "typ")
    list_filter = ("typ",)
    search_fields = ("nazwa",)


@admin.register(StanMagazynowy)
class StanMagazynowyAdmin(admin.ModelAdmin):
    list_display = ("produkt", "lokalizacja", "ilosc")
    list_filter = ("lokalizacja", "produkt")
    search_fields = ("produkt__nazwa", "lokalizacja__nazwa")


@admin.register(Zapotrzebowanie)
class ZapotrzebowanieAdmin(admin.ModelAdmin):
    list_display = (
        "produkt",
        "punkt",
        "data_dostawy",
        "ilosc",
        "status",
    )
    list_filter = ("status", "punkt", "data_dostawy")
    search_fields = ("produkt__nazwa", "punkt__nazwa")
    date_hierarchy = "data_dostawy"

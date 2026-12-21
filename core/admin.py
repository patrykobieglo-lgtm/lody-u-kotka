
from django.contrib import admin
from .models import (
    Produkt,
    Lokalizacja,
    StanMagazynowy,
    Zapotrzebowanie,
    PozycjaZapotrzebowania,
    ProfilPracownika,
)


class StanMagazynowyInline(admin.TabularInline):
    model = StanMagazynowy
    extra = 0
    fields = ("lokalizacja", "ilosc")
    autocomplete_fields = ("lokalizacja",)


@admin.register(Produkt)
class ProduktAdmin(admin.ModelAdmin):
    list_display = ("nazwa", "aktywny", "data_dodania")
    list_filter = ("aktywny",)
    search_fields = ("nazwa",)
    inlines = [StanMagazynowyInline]

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        for lokalizacja in Lokalizacja.objects.all():
            StanMagazynowy.objects.get_or_create(
                produkt=obj,
                lokalizacja=lokalizacja,
                defaults={"ilosc": 0}
            )


@admin.register(Lokalizacja)
class LokalizacjaAdmin(admin.ModelAdmin):
    list_display = ("nazwa", "typ")
    list_filter = ("typ",)
    search_fields = ("nazwa",)


@admin.register(StanMagazynowy)
class StanMagazynowyAdmin(admin.ModelAdmin):
    list_display = ("produkt", "lokalizacja", "ilosc")
    list_editable = ("ilosc",)
    list_filter = ("lokalizacja", "produkt")
    search_fields = ("produkt__nazwa", "lokalizacja__nazwa")


class PozycjaZapotrzebowaniaInline(admin.TabularInline):
    model = PozycjaZapotrzebowania
    extra = 0
    autocomplete_fields = ("produkt",)


@admin.register(Zapotrzebowanie)
class ZapotrzebowanieAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "punkt",
        "data_dostawy",
        "status",
        "data_utworzenia",
    )
    list_filter = ("status", "punkt", "data_dostawy")
    search_fields = ("punkt__nazwa",)
    date_hierarchy = "data_dostawy"
    inlines = [PozycjaZapotrzebowaniaInline]

    readonly_fields = (
        "utworzyl",
        "data_utworzenia",
        "zatwierdzil",
        "data_zatwierdzenia",
        "zrealizowal",
        "data_dostarczenia",
    )


@admin.register(ProfilPracownika)
class ProfilPracownikaAdmin(admin.ModelAdmin):
    list_display = ("uzytkownik", "lokalizacja")
    list_filter = ("lokalizacja",)
    search_fields = (
        "uzytkownik__username",
        "uzytkownik__first_name",
        "uzytkownik__last_name",
    )
    autocomplete_fields = ("uzytkownik", "lokalizacja")


@admin.register(PozycjaZapotrzebowania)
class PozycjaZapotrzebowaniaAdmin(admin.ModelAdmin):
    list_display = (
        "zapotrzebowanie",
        "produkt",
        "ilosc",
        "ilosc_zatwierdzona",
    )
    list_filter = ("produkt", "zapotrzebowanie__status")
    search_fields = (
        "produkt__nazwa",
        "zapotrzebowanie__punkt__nazwa",
    )
    autocomplete_fields = ("produkt", "zapotrzebowanie")

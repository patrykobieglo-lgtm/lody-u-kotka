
from django.db import models
from django.conf import settings


class Produkt(models.Model):
    nazwa = models.CharField(max_length=150, unique=True)
    aktywny = models.BooleanField(default=True)
    data_dodania = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nazwa

    class Meta:
        ordering = ["nazwa"]
        verbose_name = "Produkt"
        verbose_name_plural = "Produkty"


class Lokalizacja(models.Model):

    TYPY = [
        ("MAGAZYN", "Magazyn główny"),
        ("PUNKT", "Punkt sprzedaży"),
    ]

    nazwa = models.CharField(max_length=100, unique=True)
    typ = models.CharField(max_length=20, choices=TYPY)

    def __str__(self):
        return self.nazwa

    class Meta:
        ordering = ["id"]
        verbose_name = "Lokalizacja"
        verbose_name_plural = "Lokalizacje"


class StanMagazynowy(models.Model):
    produkt = models.ForeignKey(
        Produkt,
        on_delete=models.CASCADE,
        related_name="stany"
    )

    lokalizacja = models.ForeignKey(
        Lokalizacja,
        on_delete=models.CASCADE,
        related_name="stany"
    )

    ilosc = models.PositiveIntegerField(default=0)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["produkt", "lokalizacja"],
                name="unikalny_stan_produktu_w_lokalizacji"
            )
        ]
        verbose_name = "Stan magazynowy"
        verbose_name_plural = "Stany magazynowe"

    def __str__(self):
        return f"{self.produkt} - {self.lokalizacja}: {self.ilosc} szt."


class ProfilPracownika(models.Model):
    uzytkownik = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profil_pracownika"
    )

    lokalizacja = models.ForeignKey(
        Lokalizacja,
        on_delete=models.PROTECT,
        related_name="pracownicy",
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.uzytkownik.username} - {self.lokalizacja}"

    class Meta:
        verbose_name = "Profil pracownika"
        verbose_name_plural = "Profile pracowników"


class Zapotrzebowanie(models.Model):

    STATUSY = [
        ("NOWE", "Nowe"),
        ("ZATWIERDZONE", "Zatwierdzone"),
        ("ODRZUCONE", "Odrzucone"),
        ("DOSTARCZONE", "Dostarczone"),
    ]

    punkt = models.ForeignKey(
        Lokalizacja,
        on_delete=models.PROTECT,
        related_name="zapotrzebowania"
    )

    data_dostawy = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUSY,
        default="NOWE"
    )

    uwagi_admina = models.TextField(
        blank=True,
        verbose_name="Uwagi administratora"
    )

    utworzyl = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="utworzone_zapotrzebowania"
    )

    zatwierdzil = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="zatwierdzone_zapotrzebowania"
    )

    data_zatwierdzenia = models.DateTimeField(
        null=True,
        blank=True
    )

    zrealizowal = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="zrealizowane_zapotrzebowania"
    )

    data_dostarczenia = models.DateTimeField(
        null=True,
        blank=True
    )

    data_utworzenia = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["data_dostawy", "punkt"]
        verbose_name = "Zapotrzebowanie"
        verbose_name_plural = "Zapotrzebowania"

    def __str__(self):
        return f"{self.punkt} - dostawa {self.data_dostawy}"


class PozycjaZapotrzebowania(models.Model):

    zapotrzebowanie = models.ForeignKey(
        Zapotrzebowanie,
        on_delete=models.CASCADE,
        related_name="pozycje"
    )

    produkt = models.ForeignKey(
        Produkt,
        on_delete=models.PROTECT,
        related_name="pozycje_zapotrzebowan"
    )

    ilosc = models.PositiveIntegerField(
        verbose_name="Ilość zgłoszona"
    )

    ilosc_zatwierdzona = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Ilość zatwierdzona"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["zapotrzebowanie", "produkt"],
                name="unikalny_produkt_w_zapotrzebowaniu"
            )
        ]
        verbose_name = "Pozycja zapotrzebowania"
        verbose_name_plural = "Pozycje zapotrzebowania"

    def __str__(self):
        return f"{self.produkt} - {self.ilosc} szt."


from django.db import models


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


class Zapotrzebowanie(models.Model):
    STATUSY = [
        ("NOWE", "Nowe"),
        ("PRZYGOTOWANE", "Przygotowane"),
        ("DOSTARCZONE", "Dostarczone"),
    ]

    punkt = models.ForeignKey(
        Lokalizacja,
        on_delete=models.CASCADE,
        related_name="zapotrzebowania"
    )

    produkt = models.ForeignKey(
        Produkt,
        on_delete=models.CASCADE,
        related_name="zapotrzebowania"
    )

    data_dostawy = models.DateField()
    ilosc = models.PositiveIntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=STATUSY,
        default="NOWE"
    )

    data_utworzenia = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["data_dostawy", "punkt"]
        verbose_name = "Zapotrzebowanie"
        verbose_name_plural = "Zapotrzebowania"

    def __str__(self):
        return f"{self.punkt} - {self.produkt}: {self.ilosc} szt."

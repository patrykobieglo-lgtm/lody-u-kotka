
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('magazyn/', views.magazyn, name='magazyn'),
    path('grafiki/', views.grafiki, name='grafiki'),
    path('pracownicy/', views.pracownicy, name='pracownicy'),
    path('ustawienia/', views.ustawienia, name='ustawienia'),
]

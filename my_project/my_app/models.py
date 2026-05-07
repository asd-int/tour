from tkinter.constants import CASCADE

from django.db import models
from django.db.models import DecimalField
from django.forms import CharField


# Create your models here.

class Status(models.Model):
    name = models.CharField(max_length=100)

class Napravlenie(models.Model):
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

class Aviacompany(models.Model):
    name = models.CharField(max_length=100)

class Aviaport(models.Model):
    name = models.CharField(max_length=100)

class Perelet(models.Model):
    aviacompany_id = models.ForeignKey(Aviacompany, on_delete=models.CASCADE)
    date_vilet = models.DateField()
    date_vozvr = models.DateField()
    aviaport = models.ForeignKey(Aviaport, on_delete=models.CASCADE)

class Hotel(models.Model):
    name = models.CharField(max_length=100)
    stars = models.CharField(max_length=100)
    description = models.CharField(max_length=100)

class Tip(models.Model):
    name = models.CharField(max_length=100)

class Touroperator(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    licensia = models.BooleanField()
    telefon = models.CharField(max_length=100)
    email = models.CharField(max_length=100)

class Tour(models.Model):
    touroperator_id = models.ForeignKey(Touroperator, on_delete=models.CASCADE)
    napravlenie_id = models.ForeignKey(Napravlenie, on_delete=models.CASCADE)
    tip_id = models.ForeignKey(Tip, on_delete=models.CASCADE)
    comfort_level = models.CharField(max_length=100)
    hotel_id = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    perelet_id = models.ForeignKey(Perelet, on_delete=models.CASCADE)

class Manager(models.Model):
    FIO = models.CharField(max_length=100)
    login = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)

class Tourist(models.Model):
    FIO = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    telefon = models.CharField(max_length=100)
    date_registration = models.DateField

class Participant(models.Model):
    FIO = models.CharField(max_length=100)
    birth_date = models.DateField

class Bron(models.Model):
    date_oform = models.DateField
    status_id = models.ForeignKey(Status, on_delete=models.CASCADE)
    participant_id = models.ForeignKey(Participant, on_delete=models.CASCADE)
    itog_summ = models.CharField(max_length=100)
    manager_id = models.ForeignKey(Manager, on_delete=models.CASCADE)

class Otziv(models.Model):
    manager_id = models.ForeignKey(Manager, on_delete=models.CASCADE)
    tour_id = models.ForeignKey(Tour, on_delete=models.CASCADE)
    tourist_id = models.ForeignKey(Tourist, on_delete=models.CASCADE)
    tekst = models.CharField(max_length=100)
    mark = models.IntegerField
    data = models.DateField






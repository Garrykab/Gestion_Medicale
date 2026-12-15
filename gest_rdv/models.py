from django.db import models

# Create your models here.

class Patient(models.Model):
    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    last_name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    date_naissance = models.DateField()
    telephone = models.CharField(max_length=20, unique=True)
    num_dossier = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} {self.last_name} ({self.num_dossier})"
    
class Medecin (models.Model):
    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=30, unique=True)
    last_name = models.CharField(max_length=30, unique=True)
    Spécialité = models.CharField(max_length=50, unique= True)
    Matricule = models.CharField(max_length=30)
    statut = models.CharField(max_length=30)  

    def __str__(self):
        return f"{self.name} {self.last_name} ({self.Matricule})"
    
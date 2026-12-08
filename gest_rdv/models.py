from django.db import models

# Create your models here.

class Patient(models.Model):
    id = models.AutoField(unique=True)
    name = models.CharField(max_length=100, unique=True)
    last_name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    date_naissance = models.DateField()
    telephone = models.CharField(max_length=20, unique=True)
    num_dossier = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} {self.last_name} ({self.num_dossier})"

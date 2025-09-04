from django.db import models
from django.contrib.auth.models import User

class Pet(models.Model):
    SPECIES = [
        ("dog","Dog"),("cat","Cat"),("bird","Bird"),("other","Other"),
    ]
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="pets")
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=20, choices=SPECIES)
    breed = models.CharField(max_length=100, blank=True)
    sex = models.CharField(max_length=10, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    photo = models.ImageField(upload_to="pet_photos/", null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.species})"

 

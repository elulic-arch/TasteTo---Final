
from django.db import models

class Place(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='places/')
    address = models.CharField(max_length=255, blank=True)
    website = models.URLField(blank=True)









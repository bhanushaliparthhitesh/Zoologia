from django.db import models

class Taxonomy(models.Model):
    kingdom = models.CharField(max_length=100)
    phylum = models.CharField(max_length=100)
    class_name = models.CharField(max_length=100)
    order = models.CharField(max_length=100)
    family = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.class_name} - {self.family}"

class Animal(models.Model):
    STATUS_CHOICES = (
        ('EX', 'Extinct'),
        ('CR', 'Critically Endangered'),
        ('EN', 'Endangered'),
        ('VU', 'Vulnerable'),
        ('NT', 'Near Threatened'),
        ('LC', 'Least Concern'),
        ('DD', 'Data Deficient'),
        ('NE', 'Not Evaluated'),
    )

    common_name = models.CharField(max_length=200)
    scientific_name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    image_url = models.CharField(max_length=500)
    description = models.TextField()
    conservation_status = models.CharField(max_length=2, choices=STATUS_CHOICES)
    
    # JSONFields for flexible schema matching frontend
    # Stores {"weight": "...", "lifespan": "..."}
    characteristics = models.JSONField(default=dict)
    
    # Stores GeoJSON for Leaflet map
    native_range = models.JSONField(default=dict)
    
    # One-to-One relationship to match animal.taxonomy.field access pattern
    taxonomy = models.OneToOneField(Taxonomy, on_delete=models.CASCADE, related_name='animal')

    def __str__(self):
        return self.common_name

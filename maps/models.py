# maps/models.py
from django.db import models

class Capital(models.Model):
    city = models.CharField("City", max_length=120)
    province = models.CharField("Province", max_length=120, blank=True, null=True)
    latitude = models.FloatField("Latitude")
    longitude = models.FloatField("Longitude")

    # Optional climate / typology fields (puedes llenarlos después)
    typology = models.CharField("Typology", max_length=80, blank=True, null=True)
    aod = models.FloatField("AOD", blank=True, null=True)
    albedo = models.FloatField("Albedo", blank=True, null=True)
    cloudiness = models.FloatField("Cloudiness", blank=True, null=True)

    class Meta:
        verbose_name = "Capital"
        verbose_name_plural = "Capitals"

    def __str__(self):
        if self.province:
            return f"{self.city} ({self.province})"
        return self.city

from django.db import models
from django.utils.timezone import now

# Create your models here.
class Varos(models.Model):
    varosNev = models.CharField(max_length=200)

    def __str__(self):
        return self.varosNev
    
    class Meta:
        verbose_name_plural = "Városok"

class Utca(models.Model):
    utcaNev = models.CharField(max_length=300)
    varos = models.ForeignKey(Varos, on_delete=models.CASCADE)

    def __str__(self):
        return self.utcaNev
    class Meta:
        verbose_name_plural = "Utcák"

class Bejelentes(models.Model):
    idopont = models.DateTimeField(default=now)
    utca = models.ForeignKey(Utca, on_delete=models.CASCADE)    
    hazszam = models.CharField(max_length=150)
    lampatestek = models.PositiveIntegerField()
    bejelento = models.CharField(max_length=200)

    def __str__(self):
        return self.bejelento
    class Meta:
        verbose_name_plural = "Bejelentések"    
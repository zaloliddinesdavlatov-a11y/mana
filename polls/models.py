from django.db import models

class Phone(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    xotira = models.CharField(max_length=50)
    ram = models.CharField(max_length=50)
    kamera = models.CharField(max_length=100)
    batareya = models.CharField(max_length=100)
    rang = models.CharField(max_length=50)
    narx = models.IntegerField()
    omborda_bormi = models.BooleanField(default=True)
    rasm = models.ImageField(upload_to='phones/', null=True, blank=True)

    def __str__(self):
        return f"{self.brand} {self.model}"

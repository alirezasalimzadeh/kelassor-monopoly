from django.db import models

class Bazi(models.Model):
    tarikh_sakht = models.DateTimeField(auto_now_add=True)
    nobat_feli = models.IntegerField(default=0)

class Bazikon(models.Model):
    bazi = models.ForeignKey(Bazi, on_delete=models.CASCADE)
    nam = models.CharField(max_length=100)
    pool = models.IntegerField(default=1500)
    makan = models.IntegerField(default=0)

class Khane(models.Model):
    nam = models.CharField(max_length=100)
    shomare_makan = models.IntegerField(unique=True)

class Malekiat(models.Model):
    khane = models.OneToOneField(Khane, on_delete=models.CASCADE)
    gheymat = models.IntegerField()
    malek = models.ForeignKey(Bazikon, on_delete=models.SET_NULL, null=True, blank=True)

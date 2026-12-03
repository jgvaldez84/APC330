from django.db import models

class Bond(models.Model):
    actor = models.CharField(max_length=100)
    years_active = models.CharField(max_length=20)

    def __str__(self):
        return self.actor

class Film(models.Model):
    bond =models.ForeignKey('Bond', on_delete=models.CASCADE, related_name='films')
    title = models.CharField(max_length=200)
    year = models.IntegerField()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['year']
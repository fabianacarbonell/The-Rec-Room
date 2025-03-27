from django.db import models

# Create your models here.

class Rate(models.Model):
    tvshow_name = models.CharField(max_length=200)

    def __str__(self):
        return self.tvshow_name

class Recs(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title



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

class AddedShow(models.Model):
    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    episodes = models.IntegerField()
    description = models.TextField()
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)

    def __str__(self):
        return self.title


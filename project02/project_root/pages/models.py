from django.db import models

# Create your models here.

class Page(models.Model):
    title = models.CharField(max_length=60)
    permalink = models.CharField(max_length=12, unique=True)
    bodycontent = models.TextField('Page Content', blank=True)
    pic = models.ImageField(default = 'placeholder.png', blank = True)
    seasons = models.CharField(max_length=60)
    episodes = models.CharField(max_length=60)


    def __str__(self):
        return self.title

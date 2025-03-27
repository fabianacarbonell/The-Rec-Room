from django.shortcuts import render, redirect
from . models import Rate, Recs
from django.views.generic import ListView
import random

# Create your views here.

def index(request, pagename=''):
    pagename = '/' + pagename
    pg = Rate.objects.get(permalink=pagename)
    context = {
        'title': pg.title,
        'bodycontents': pg.bodycontent,
    }
    return render(request, 'extra/ratings.html', context)

class Ratings(ListView):
    model = Rate
    template_name = 'extra/ratings.html'
    context_object_name = 'tvshows'

class Recs(ListView):
    model = Recs
    template_name = 'extra/recs.html'
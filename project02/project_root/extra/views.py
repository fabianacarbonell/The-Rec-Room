from django.shortcuts import render, redirect
from . models import Rate, Recs
from django.views.generic import ListView
import random
import requests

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
    context_object_name = 'recs_list'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        show = None
        try:
            response = requests.get('https://api.tvmaze.com/shows/75026')
            if response.status_code == 200:
                show = response.json()
        except:
            pass

        context['show'] = show
        return context
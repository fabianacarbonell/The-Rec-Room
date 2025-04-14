from django.shortcuts import render, redirect
from . models import Rate, Recs, AddedShow
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from . forms import AddedShowForm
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

class AddShowView(CreateView):
    model = AddedShow
    form_class = AddedShowForm
    template_name = 'extra/add_show.html'
    success_url = reverse_lazy('all_shows')


class AllShowsView(ListView):
    model = AddedShow
    template_name = 'extra/all_shows.html'
    context_object_name = 'shows'

class ShowUpdate(UpdateView):
  model = AddedShow
  template_name = "extra/show_update.html"
  fields = ['title', 'genre', 'episodes', 'description', 'poster']

class ShowDelete(DeleteView):
  model = AddedShow
  template_name = "extra/show_delete.html"
  success_url = reverse_lazy("all_shows")
  context_object_name = 'show'
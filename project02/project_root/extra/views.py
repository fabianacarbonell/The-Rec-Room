from django.shortcuts import render, redirect
from . models import Rate, Recs, AddedShow
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from . forms import AddedShowForm
import requests
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('pages-index')
    else:
        form = UserCreationForm()
    
    return render(request, 'extra/registration.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('pages-index')
    else:
        form = AuthenticationForm()
    return render(request, 'extra/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('pages-index')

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
  success_url = reverse_lazy("all_shows")

class ShowDelete(DeleteView):
  model = AddedShow
  template_name = "extra/show_delete.html"
  success_url = reverse_lazy("all_shows")
  context_object_name = 'show'
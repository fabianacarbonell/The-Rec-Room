from django.shortcuts import render
from django.http import HttpResponse
from .models import Page
import requests

# index.html views
def index(request, pagename=''):
    pagename = '/'
    pg = Page.objects.get(permalink=pagename)
 
    context = {
        'title': pg.title,
        'page_list': Page.objects.all(),
    }
    return render(request, 'index.html', context)



# content views
SHOWS_BY_PAGE = {
    '/rec1': 169,   #Breaking bad
    '/rec2': 179,  # The Wire
    '/rec3': 527,  # The Sopranos
}

def content(request, pagename=''):
    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)


    show = None
    show_id = SHOWS_BY_PAGE.get(pagename)

    if show_id:
        url = f'https://api.tvmaze.com/shows/{show_id}'
        try:
            response = requests.get(url)
            if response.status_code == 200:
                show = response.json()
        except:
            pass
    
    context = {
        'title': pg.title,
        'bodycontents': pg.bodycontent,
        'page_list': Page.objects.all(),
        'pic': pg.pic,
        'show': show,
        'seasons': pg.seasons,
        'episodes': pg.episodes
    }
    return render(request, 'pages/content.html', context)

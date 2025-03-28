from django.shortcuts import render
from django.http import HttpResponse
from .models import Page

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
def content(request, pagename=''):
    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)
    context = {
        'title': pg.title,
        'bodycontents': pg.bodycontent,
        'page_list': Page.objects.all(),
        'pic': pg.pic,
    }
    return render(request, 'pages/content.html', context)

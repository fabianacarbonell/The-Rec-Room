from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from .models import Page
import requests
from django.core.mail import send_mail, get_connection
from .contact import ContactForm

# index.html views
def index(request, pagename=''):
    pagename = '/'
    pg = Page.objects.get(permalink=pagename)
 
    context = {
        'title': pg.title,
        'page_list': Page.objects.all(),
    }
    return render(request, 'index.html', context)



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
        'show': show,
        'seasons': pg.seasons,
        'episodes': pg.episodes
    }
    return render(request, 'pages/content.html', context)



def contact(request):
	submitted = False
	if request.method == 'POST':
		form = ContactForm(request.POST)
		if form.is_valid():
			cd = form.cleaned_data
			con = get_connection('django.core.mail.backends.console.EmailBackend')
			send_mail(
				cd['subject'],
				cd['message'],
				cd.get('email', 'noreply@dcu.ie'),
				['fabiana.carbonellnavas2@mail.dcu.ie'],
				connection=con
			)
			return HttpResponseRedirect('/contact?submitted=True')
	else:
		form = ContactForm()
		if 'submitted' in request.GET:
			submitted = True
	context = {
		'form': form,
		'page_list': Page.objects.all(),
		'submitted': submitted
	}
	return render(request, 'pages/contact.html', context)

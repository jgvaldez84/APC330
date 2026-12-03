from django.shortcuts import render
from website.models import Bond, Film


# Create your views here.
def home(request):
    return render(request, 'website/index.html')

def connery(request):
    return render(request, 'website/connery.html')

def lazenby(request):
    return render(request, 'website/lazenby.html')

def moore(request):
    return render(request, 'website/moore.html')

def dalton(request):
    return render(request, 'website/dalton.html')

def brosnan(request):
    return render(request, 'website/brosnan.html')

def craig(request):
    return render(request, 'website/craig.html')

def survey(request):
    bonds = Bond.objects.all()
    selected_bond = None
    films = None
    selected_film = None

    if request.method == 'POST':
        bond_id = request.POST.get('bond_id')
        film_id = request.POST.get('film_id')

        if bond_id:
            selected_bond = Bond.objects.get(id=bond_id)
            films = selected_bond.films.all()

        if film_id:
            selected_film = Film.objects.get(id=film_id)
            selected_bond = selected_film.bond
            films = selected_bond.films.all()

    return render(request, 'website/survey.html', {
        'bonds': bonds,
        'selected_bond': selected_bond,
        'films': films,
        'selected_film': selected_film,
    })

from django.shortcuts import render
from .models import Tour

# Create your views here.

def tour_cards(request):
    search_tour = request.GET.get('search_tour')
    filter_tour = request.GET.get('filter_tour')

    tours = Tour.objects.all()

    context = {
        'my_tours': tours,
        'search_tour': search_tour,
        'filter_tour': filter_tour
    }

    return render(request, 'tours.html',context)

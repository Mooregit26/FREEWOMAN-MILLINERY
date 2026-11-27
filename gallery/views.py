from django.shortcuts import render

from .models import Fascinator


def home(request):
    fascinators = Fascinator.objects.filter(is_available=True).order_by('-date_uploaded')

    return render(request, 'gallery/home.html', {
        'fascinators': fascinators
    })


def about(request):
    return render(request, 'gallery/about.html')
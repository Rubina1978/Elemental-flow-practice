from django.shortcuts import render
from .models import Method, HomeIntro
# Create your views here.


def home(request):
    methods = Method.objects.all()
    explanation = HomeIntro.objects.first()

    return render(request, 'home_page/home.html',
                  {'methods': methods,
                   'explanation': explanation }
                  )

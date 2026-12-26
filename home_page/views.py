from django.shortcuts import render
from .models import Method
# Create your views here.


def home(request):
    methods = Method.objects.all()

    return render(request, 'home_page/home.html',
                  {'methods': methods}
                  )

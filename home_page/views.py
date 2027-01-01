from django.shortcuts import render, get_object_or_404
from .models import Method, HomeIntro
# Create your views here.


def home(request):
    methods = Method.objects.all()
    explanation = HomeIntro.objects.first()

    return render(request, 'home_page/home.html',
                  {'methods': methods,
                   'explanation': explanation}
                  )


def method_detail(request, slug):
    method = get_object_or_404(Method, slug=slug)
    return render(request, 'home_page/method_detail.html', {'method': method})

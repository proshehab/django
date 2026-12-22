from django.shortcuts import render

# Create your views here.

def HomeView(request):
    return render(request, 'layouts/base.html')

def AboutView(request):
    return render(request, 'layouts/about.html')
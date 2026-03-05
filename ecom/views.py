from django.shortcuts import render

def vizualizarHome(request):
    return render(request, 'home.html')
from django.shortcuts import render, redirect
from .models import Counter

def index(request):
    # Obtenemos el primer contador o lo creamos
    counter, created = Counter.objects.get_or_create(id=1)

    if request.method == 'POST':
        counter.count += 1
        counter.save()
        return redirect('index')

    return render(request, 'clicker/index.html', {'counter': counter})
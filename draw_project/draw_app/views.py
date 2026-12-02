from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


def drawing(request):
  return render(request, 'drawing.html')

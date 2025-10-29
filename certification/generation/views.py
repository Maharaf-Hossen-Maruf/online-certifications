from django.shortcuts import render

# Create your views here.
def home(r):
    return render(r,"generation/home.html")

def results(r):
    return render(r,"generation/results.html")

def not_found(r):
    return render(r,"generation/not_found.html")
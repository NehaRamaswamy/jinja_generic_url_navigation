from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def Villa(request):
    return render(request,'Villa.html')
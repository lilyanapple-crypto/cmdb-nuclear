from operator import index
from django.shortcuts import render, HttpResponse,redirect
from .models import Host
from .form import hostform


def index(request):
    host_list = Host.objects.all()
    return render(request, "main.html", {"host_list": host_list})

def add(request):
    if request.method == 'POST':
        form = hostform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = hostform()
    return render(request, "add.html", {'form': form})
# Create your views here.

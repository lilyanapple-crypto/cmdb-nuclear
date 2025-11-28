from operator import index
from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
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

def edit(request, pk):
    instance = get_object_or_404(Host, pk=pk)
    if request.method == 'POST':
        form = hostform(request.POST, instance=instance)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = hostform(instance=instance)
    return render(request, "edit.html", {'form': form, 'host': instance})

def delete(request, pk):
    instance = get_object_or_404(Host, pk=pk)
    if request.method == 'POST':
        instance.delete()
        return redirect('index')
    return redirect('index')
# Create your views here.

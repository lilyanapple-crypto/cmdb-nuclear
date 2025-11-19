from operator import index
from django.shortcuts import render, HttpResponse
from .models import Host


def index(request):
    host_list = Host.objects.all()
    return render(request, "main.html", {"host_list": host_list})
def cmdb(request):
    return HttpResponse("You're at the cmdb.")



# Create your views here.

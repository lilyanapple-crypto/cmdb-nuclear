from django import forms 
from django.forms.widgets import TextInput
from .models import Host

class hostform(forms.ModelForm):
    class Meta:
        model = Host
        exclude = ('id',)
        widgets = {
            'hostname': TextInput(attrs={'class': 'form-control', 'placeholder': '主机名'}),
            'ip': TextInput(attrs={'class': 'form-control', 'placeholder': 'IP地址'}),
            'disk': TextInput(attrs={'class': 'form-control', 'placeholder': '磁盘'}),
            'mem': TextInput(attrs={'class': 'form-control', 'placeholder': '内存'}),
            'cpu': TextInput(attrs={'class': 'form-control', 'placeholder': 'CPU'}),
            'desc': TextInput(attrs={'class': 'form-control', 'placeholder': '描述'}),
        }
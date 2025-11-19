from django.db import models

# Create your models here.
class Host(models.Model):
    hostname = models.CharField(max_length=255, verbose_name='主机名', unique=True, blank=False)
    ip = models.GenericIPAddressField(max_length=255, verbose_name='IP地址' ,blank=False)
    disk = models.CharField(max_length=255, null=True, blank=True, verbose_name='磁盘')
    mem = models.CharField(max_length=255, null=True, blank=True, verbose_name='内存')
    cpu = models.CharField(max_length=255, null=True, blank=True, verbose_name='CPU')
    desc = models.CharField(max_length=255, null=True, blank=True, verbose_name='描述')
    
    def __str__(self):
        return self.hostname

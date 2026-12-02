from django.db import models
from django.conf import settings
class Customer(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True)
    name=models.CharField('Nama',max_length=150)
    phone=models.CharField('Telepon',max_length=25)
    address=models.TextField('Alamat')
    def __str__(self): return self.name

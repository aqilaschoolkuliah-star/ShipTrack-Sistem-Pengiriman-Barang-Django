from django import forms
from django.contrib.auth.models import User
from .models import Customer
class CustomerForm(forms.ModelForm):
    class Meta: model=Customer; fields=['name','phone','address','user']
    def __init__(self,*a,staff=False,**kw):
        super().__init__(*a,**kw)
        self.fields['user'].queryset=User.objects.filter(groups__name='Pelanggan')
        if staff: self.fields.pop('user')

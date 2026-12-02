from django import forms
from django.contrib.auth.models import User
from .models import Shipment,Status,TRANSITIONS
class ShipmentForm(forms.ModelForm):
    class Meta:
        model=Shipment
        exclude=['tracking_number','status','created_at','updated_at']
        widgets={k:forms.DateInput(attrs={'type':'date'},format='%Y-%m-%d') for k in ['shipping_date','estimated_arrival']}
    def __init__(self,*args,user=None,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['officer'].queryset=User.objects.filter(groups__name='Petugas',is_active=True)
        if user and user.groups.filter(name='Petugas').exists():
            self.fields['officer'].queryset=User.objects.filter(pk=self.instance.officer_id if self.instance.pk else user.pk); self.fields['officer'].initial=user
    def clean(self):
        d=super().clean()
        if d.get('estimated_arrival') and d.get('shipping_date') and d['estimated_arrival']<d['shipping_date']: self.add_error('estimated_arrival','Estimasi tidak boleh mendahului tanggal pengiriman.')
        return d
class StatusForm(forms.Form):
    status=forms.ChoiceField(label='Status baru')
    note=forms.CharField(label='Catatan',required=False,widget=forms.Textarea,max_length=1000)
    def __init__(self,*a,shipment,**kw):
        super().__init__(*a,**kw); self.fields['status'].choices=[(s,Status(s).label) for s in TRANSITIONS[shipment.status]]

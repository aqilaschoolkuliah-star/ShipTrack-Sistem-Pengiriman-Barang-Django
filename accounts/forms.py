from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from customers.models import Customer
class AccountForm(forms.Form):
    username=forms.CharField(max_length=150)
    password=forms.CharField(required=False,widget=forms.PasswordInput)
    role=forms.ChoiceField(choices=[(r,r) for r in ('Administrator','Petugas','Pelanggan')])
    active=forms.BooleanField(required=False,initial=True,label='Aktif')
    customer=forms.ModelChoiceField(Customer.objects.all(),required=False,label='Profil pelanggan')
    def __init__(self,*a,instance=None,**kw):
        self.instance=instance; super().__init__(*a,**kw)
    def clean(self):
        d=super().clean(); u=self.instance
        if User.objects.filter(username=d.get('username')).exclude(pk=u.pk if u else None).exists(): self.add_error('username','Username sudah digunakan.')
        if not u and not d.get('password'): self.add_error('password','Password wajib.')
        if d.get('password'):
            try: validate_password(d['password'],u)
            except forms.ValidationError as e: self.add_error('password',e)
        c=d.get('customer')
        if c and (d.get('role')!='Pelanggan' or (c.user_id and (not u or c.user_id!=u.pk))): self.add_error('customer','Profil tidak tersedia untuk akun ini.')
        if d.get('role')=='Pelanggan' and not c: self.add_error('customer','Pilih profil pelanggan.')
        if u and u.is_active and u.groups.filter(name='Administrator').exists() and (not d.get('active') or d.get('role')!='Administrator') and not User.objects.filter(is_active=True,groups__name='Administrator').exclude(pk=u.pk).exists(): self.add_error('role','Administrator aktif terakhir tidak boleh dinonaktifkan atau diubah.')
        return d

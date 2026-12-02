from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User,Group
from django.contrib import messages
from django.db import transaction
from .access import allow,role
from .forms import AccountForm
from customers.models import Customer
@allow('Administrator')
def users(request):
    return render(request,'users.html',{'users':User.objects.prefetch_related('groups').order_by('username')})
@allow('Administrator')
def edit_user(request,pk=None):
    u=get_object_or_404(User,pk=pk) if pk else None
    initial={'username':u.username,'role':role(u),'active':u.is_active,'customer':Customer.objects.filter(user=u).first()} if u else {}
    form=AccountForm(request.POST if request.method=='POST' else None,initial=initial,instance=u)
    if request.method=='POST' and form.is_valid():
        d=form.cleaned_data
        with transaction.atomic():
            u=u or User(); u.username=d['username']; u.is_active=d['active']
            if d['password']: u.set_password(d['password'])
            u.save(); u.groups.set([Group.objects.get_or_create(name=d['role'])[0]])
            Customer.objects.filter(user=u).update(user=None)
            if d['customer']: Customer.objects.filter(pk=d['customer'].pk).update(user=u)
        messages.success(request,'Akun disimpan.'); return redirect('users')
    return render(request,'form.html',{'form':form,'title':'Edit akun' if pk else 'Tambah akun','back':'users'})

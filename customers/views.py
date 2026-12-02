from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.db.models import Q
from django.db.models.deletion import ProtectedError
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST
from accounts.access import allow,STAFF,role
from .models import Customer
from .forms import CustomerForm
@allow(*STAFF)
def listing(request):
    q=request.GET.get('q','').strip(); rows=Customer.objects.filter(Q(name__icontains=q)|Q(phone__icontains=q)).order_by('name','pk')
    return render(request,'customers.html',{'page':Paginator(rows,10).get_page(request.GET.get('page')),'q':q})
@allow(*STAFF)
def detail(request,pk): return render(request,'customer_detail.html',{'customer':get_object_or_404(Customer,pk=pk)})
@allow(*STAFF)
def create(request): return edit(request,None)
@allow('Administrator')
def update(request,pk): return edit(request,pk)
def edit(request,pk):
    obj=get_object_or_404(Customer,pk=pk) if pk else None
    form=CustomerForm(request.POST if request.method=='POST' else None,instance=obj,staff=role(request.user)=='Petugas')
    if request.method=='POST' and form.is_valid():
        form.save(); messages.success(request,'Data pelanggan disimpan.'); return redirect('customers')
    return render(request,'form.html',{'form':form,'title':'Edit pelanggan' if pk else 'Tambah pelanggan','back':'customers'})
@allow('Administrator')
@require_POST
def delete(request,pk):
    try: get_object_or_404(Customer,pk=pk).delete(); messages.success(request,'Pelanggan dihapus.')
    except ProtectedError: messages.error(request,'Pelanggan memiliki pengiriman dan tidak dapat dihapus.')
    return redirect('customers')

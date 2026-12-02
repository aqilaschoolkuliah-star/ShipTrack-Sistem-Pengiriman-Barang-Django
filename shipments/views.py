from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.core.exceptions import PermissionDenied,ValidationError
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils.dateparse import parse_date
from django.views.decorators.http import require_POST
from django.db import transaction
from accounts.access import allow,ALL,STAFF,visible,role
from .models import Shipment,Status,TRANSITIONS
from .forms import ShipmentForm,StatusForm
from .services import create_shipment,change_status

def filtered(request,qs):
    q=request.GET.get('q','').strip(); status=request.GET.get('status',''); start=request.GET.get('start',''); end=request.GET.get('end','')
    if q: qs=qs.filter(Q(tracking_number__icontains=q)|Q(sender_name__icontains=q)|Q(recipient_name__icontains=q))
    if status in Status.values: qs=qs.filter(status=status)
    for value,key in [(start,'shipping_date__gte'),(end,'shipping_date__lte')]:
        try: date=parse_date(value)
        except ValueError: date=None
        if date: qs=qs.filter(**{key:date})
    return qs,{'q':q,'status':status,'start':start,'end':end,'statuses':Status.choices}
@allow(*ALL)
def listing(request):
    qs,ctx=filtered(request,visible(request.user)); ctx.update(page=Paginator(qs,10).get_page(request.GET.get('page')),title='Riwayat pengiriman' if request.path.startswith('/riwayat') else 'Data pengiriman'); return render(request,'shipments.html',ctx)
@allow(*ALL)
def detail(request,pk):
    obj=get_object_or_404(visible(request.user),pk=pk); return render(request,'detail.html',{'shipment':obj,'history':obj.history.all(),'can_change':bool(TRANSITIONS[obj.status])})
@allow(*STAFF)
def edit(request,pk=None):
    obj=get_object_or_404(visible(request.user),pk=pk) if pk else None
    if obj and obj.status!='pending': raise PermissionDenied
    form=ShipmentForm(request.POST if request.method=='POST' else None,instance=obj,user=request.user)
    if request.method=='POST' and form.is_valid():
        try:
            if obj:
                with transaction.atomic():
                    if not Shipment.objects.filter(pk=obj.pk,status='pending').exists(): raise ValidationError('Paket sudah diproses.')
                    form.save()
            else: obj=create_shipment(form,request.user)
            messages.success(request,'Pengiriman disimpan.'); return redirect('shipment_detail',pk=obj.pk)
        except ValidationError as e: form.add_error(None,e)
    return render(request,'form.html',{'form':form,'title':'Edit pengiriman' if pk else 'Tambah pengiriman','back':'shipments'})
@allow('Administrator')
@require_POST
def delete(request,pk):
    with transaction.atomic():
        obj=get_object_or_404(Shipment,pk=pk)
        if obj.status!='pending': raise PermissionDenied
        obj.delete()
    messages.success(request,'Pengiriman dihapus.'); return redirect('shipments')
@allow(*STAFF)
def update_status(request,pk):
    obj=get_object_or_404(visible(request.user),pk=pk)
    if not TRANSITIONS[obj.status]: raise PermissionDenied
    form=StatusForm(request.POST if request.method=='POST' else None,shipment=obj)
    if request.method=='POST' and form.is_valid():
        try:
            change_status(obj,form.cleaned_data['status'],form.cleaned_data['note'],request.user); messages.success(request,'Status diperbarui.'); return redirect('shipment_detail',pk=pk)
        except ValidationError as e: form.add_error(None,e)
    return render(request,'form.html',{'form':form,'title':'Perbarui status '+obj.tracking_number,'back':'shipments'})

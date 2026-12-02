import csv
from django.http import HttpResponse
from django.shortcuts import render
from django.db.models import Sum
from accounts.access import allow,visible
from shipments.views import filtered
from dashboard.views import stats
from django.core.paginator import Paginator
@allow('Administrator')
def index(request):
    qs,ctx=filtered(request,visible(request.user))
    if request.GET.get('export')=='csv':
        response=HttpResponse(content_type='text/csv; charset=utf-8'); response['Content-Disposition']='attachment; filename="shiptrack.csv"'; response.write('\ufeff'); w=csv.writer(response); w.writerow(['Resi','Pengirim','Penerima','Tanggal','Status','Biaya'])
        def safe(v): return "'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@','\t','\r')) else v
        for s in qs: w.writerow([safe(v) for v in [s.tracking_number,s.sender_name,s.recipient_name,s.shipping_date,s.get_status_display(),s.shipping_cost]])
        return response
    ctx.update(cards=stats(qs),total=qs.aggregate(n=Sum('shipping_cost'))['n'] or 0,page=Paginator(qs,20).get_page(request.GET.get('page')),title='Laporan pengiriman'); return render(request,'reports.html',ctx)

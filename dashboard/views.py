from django.shortcuts import render
from django.db.models import Count
from django.db.models.functions import TruncMonth
from accounts.access import allow,ALL,visible,role
from customers.models import Customer
from shipments.models import Status

def stats(qs):
    counts={x['status']:x['n'] for x in qs.order_by().values('status').annotate(n=Count('id'))}
    return [('Total pengiriman',sum(counts.values())),*[(label,counts.get(key,0)) for key,label in Status.choices]]
@allow(*ALL)
def index(request):
    qs=visible(request.user); monthly=list(qs.order_by().annotate(month=TruncMonth('shipping_date')).values('month').annotate(n=Count('id')).order_by('month'))
    cards=stats(qs)
    if role(request.user)=='Administrator': cards.append(('Total pelanggan',Customer.objects.count()))
    return render(request,'dashboard.html',{'cards':cards,'recent':qs[:6],'monthly':{'labels':[x['month'].strftime('%m/%Y') for x in monthly],'values':[x['n'] for x in monthly]},'distribution':{'labels':[x[0] for x in cards[1:9]],'values':[x[1] for x in cards[1:9]]}})

from django.shortcuts import render
from accounts.access import allow,ALL,visible
@allow(*ALL)
def track(request):
    q=request.GET.get('resi','').strip().upper(); shipment=visible(request.user).filter(tracking_number=q).first() if q else None
    return render(request,'tracking.html',{'q':q,'shipment':shipment,'history':shipment.history.all() if shipment else []})

from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from shipments.models import Shipment

def role(user):
    if not user.is_authenticated: return ''
    for r in ('Administrator','Petugas','Pelanggan'):
        if user.groups.filter(name=r).exists(): return r
    return ''
def context(request): return {'role':role(request.user)}
def allow(*roles):
    def deco(fn):
        @login_required
        @wraps(fn)
        def wrapped(request,*a,**kw):
            if role(request.user) not in roles: raise PermissionDenied
            return fn(request,*a,**kw)
        return wrapped
    return deco
ALL=('Administrator','Petugas','Pelanggan'); STAFF=ALL[:2]
def visible(user):
    q=Shipment.objects.select_related('customer','officer')
    if role(user) in STAFF: return q
    if role(user)=='Pelanggan': return q.filter(customer__user=user)
    return q.none()

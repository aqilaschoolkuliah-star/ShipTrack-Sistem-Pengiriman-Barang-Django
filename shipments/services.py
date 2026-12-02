import secrets
from django.db import transaction, IntegrityError
from django.utils import timezone
from django.core.exceptions import ValidationError
from .models import Shipment,TrackingHistory,TRANSITIONS

def create_shipment(form,user):
    for i in range(8):
        try:
            with transaction.atomic():
                obj=form.save(commit=False); obj.pk=None
                obj.tracking_number=f'ST-{timezone.localdate():%Y%m%d}-{secrets.token_hex(4).upper()}'
                obj.status='pending'; obj.save(force_insert=True)
                TrackingHistory.objects.create(shipment=obj,changed_by=user,status='pending',note='Paket dicatat')
                return obj
        except IntegrityError:
            if not Shipment.objects.filter(tracking_number=obj.tracking_number).exists(): raise
    raise ValidationError('Gagal membuat resi unik. Coba lagi.')

def change_status(obj,new,note,user):
    with transaction.atomic():
        if new not in TRANSITIONS.get(obj.status,[]): raise ValidationError('Perubahan status tidak diizinkan.')
        if Shipment.objects.filter(pk=obj.pk,status=obj.status).update(status=new,updated_at=timezone.now())!=1:
            raise ValidationError('Status telah berubah. Muat ulang halaman.')
        TrackingHistory.objects.create(shipment=obj,changed_by=user,status=new,note=note)

from django.db import models
from django.conf import settings
from django.db.models import Q,F
from django.core.validators import MinValueValidator
from decimal import Decimal
from customers.models import Customer
class Status(models.TextChoices):
    PENDING='pending','Pending'
    RECEIVED='received','Barang Diterima'
    PROCESS='process','Dalam Proses'
    TRANSIT='transit','Dalam Pengiriman'
    ARRIVED='arrived','Barang Tiba di Tujuan'
    DELIVERED='delivered','Berhasil Diterima'
    FAILED='failed','Pengiriman Gagal'
    RETURNED='returned','Dikembalikan'
TRANSITIONS={'pending':['received'],'received':['process'],'process':['transit'],'transit':['arrived','failed'],'arrived':['delivered','failed'],'failed':['transit','returned'],'delivered':[],'returned':[]}
class Shipment(models.Model):
    tracking_number=models.CharField(max_length=32,unique=True,editable=False)
    customer=models.ForeignKey(Customer,on_delete=models.PROTECT,verbose_name='Pelanggan')
    officer=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,verbose_name='Petugas')
    sender_name=models.CharField('Nama pengirim',max_length=150)
    sender_phone=models.CharField('Telepon pengirim',max_length=25)
    sender_address=models.TextField('Alamat pengirim')
    recipient_name=models.CharField('Nama penerima',max_length=150)
    recipient_phone=models.CharField('Telepon penerima',max_length=25)
    recipient_address=models.TextField('Alamat penerima')
    item_name=models.CharField('Nama barang',max_length=150)
    item_type=models.CharField('Jenis barang',max_length=80)
    weight=models.DecimalField('Berat (kg)',max_digits=8,decimal_places=2,validators=[MinValueValidator(Decimal('0.01'))])
    shipping_cost=models.DecimalField('Biaya (Rp)',max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])
    shipping_date=models.DateField('Tanggal pengiriman',db_index=True)
    estimated_arrival=models.DateField('Estimasi tiba')
    status=models.CharField(max_length=24,choices=Status.choices,default=Status.PENDING,db_index=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        ordering=['-created_at']
        constraints=[models.CheckConstraint(condition=Q(weight__gt=0),name='weight_positive'),models.CheckConstraint(condition=Q(shipping_cost__gte=0),name='cost_nonnegative'),models.CheckConstraint(condition=Q(estimated_arrival__gte=F('shipping_date')),name='arrival_valid'),models.CheckConstraint(condition=Q(status__in=Status.values),name='status_valid')]
    def __str__(self): return self.tracking_number
class TrackingHistory(models.Model):
    shipment=models.ForeignKey(Shipment,on_delete=models.CASCADE,related_name='history')
    changed_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
    status=models.CharField(max_length=24,choices=Status.choices)
    note=models.TextField(blank=True)
    timestamp=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=['timestamp','pk']

from django.db import migrations,models
import django.db.models.deletion
from django.conf import settings
from django.core.validators import MinValueValidator
from decimal import Decimal
CHOICES=[('pending','Pending'),('received','Barang Diterima'),('process','Dalam Proses'),('transit','Dalam Pengiriman'),('arrived','Barang Tiba di Tujuan'),('delivered','Berhasil Diterima'),('failed','Pengiriman Gagal'),('returned','Dikembalikan')]
class Migration(migrations.Migration):
    initial=True
    dependencies=[migrations.swappable_dependency(settings.AUTH_USER_MODEL),('customers','0001_initial')]
    operations=[migrations.CreateModel(name='Shipment',fields=[
        ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
        ('tracking_number',models.CharField(max_length=32,unique=True,editable=False)),
        ('sender_name',models.CharField('Nama pengirim',max_length=150)),('sender_phone',models.CharField('Telepon pengirim',max_length=25)),('sender_address',models.TextField('Alamat pengirim')),
        ('recipient_name',models.CharField('Nama penerima',max_length=150)),('recipient_phone',models.CharField('Telepon penerima',max_length=25)),('recipient_address',models.TextField('Alamat penerima')),
        ('item_name',models.CharField('Nama barang',max_length=150)),('item_type',models.CharField('Jenis barang',max_length=80)),
        ('weight',models.DecimalField('Berat (kg)',max_digits=8,decimal_places=2,validators=[MinValueValidator(Decimal('0.01'))])),('shipping_cost',models.DecimalField('Biaya (Rp)',max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])),
        ('shipping_date',models.DateField('Tanggal pengiriman',db_index=True)),('estimated_arrival',models.DateField('Estimasi tiba')),('status',models.CharField(max_length=24,choices=CHOICES,default='pending',db_index=True)),('created_at',models.DateTimeField(auto_now_add=True)),('updated_at',models.DateTimeField(auto_now=True)),
        ('customer',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='customers.customer',verbose_name='Pelanggan')),('officer',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to=settings.AUTH_USER_MODEL,verbose_name='Petugas'))],options={'ordering':['-created_at']}),
        migrations.CreateModel(name='TrackingHistory',fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('status',models.CharField(max_length=24,choices=CHOICES)),('note',models.TextField(blank=True)),('timestamp',models.DateTimeField(auto_now_add=True)),('changed_by',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to=settings.AUTH_USER_MODEL)),('shipment',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='history',to='shipments.shipment'))],options={'ordering':['timestamp','pk']}),
        migrations.AddConstraint(model_name='shipment',constraint=models.CheckConstraint(condition=models.Q(weight__gt=0),name='weight_positive')),
        migrations.AddConstraint(model_name='shipment',constraint=models.CheckConstraint(condition=models.Q(shipping_cost__gte=0),name='cost_nonnegative')),
        migrations.AddConstraint(model_name='shipment',constraint=models.CheckConstraint(condition=models.Q(estimated_arrival__gte=models.F('shipping_date')),name='arrival_valid')),
        migrations.AddConstraint(model_name='shipment',constraint=models.CheckConstraint(condition=models.Q(status__in=[x[0] for x in CHOICES]),name='status_valid'))]

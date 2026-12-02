from datetime import timedelta
from django.conf import settings
from django.core.management.base import BaseCommand,CommandError
from django.contrib.auth.models import User,Group,Permission
from django.db import transaction
from django.utils import timezone
from customers.models import Customer
from shipments.models import Shipment,TrackingHistory
from shipments.services import change_status
class Command(BaseCommand):
    help='Membuat data demonstrasi fiktif (hanya DEBUG=True).'
    @transaction.atomic
    def handle(self,*args,**options):
        if not settings.DEBUG: raise CommandError('Seed hanya untuk lingkungan lokal DEBUG=True.')
        permissions={'Administrator':['add_customer','change_customer','delete_customer','view_customer','add_shipment','change_shipment','delete_shipment','view_shipment','add_trackinghistory','view_trackinghistory','add_user','change_user','view_user'], 'Petugas':['add_customer','view_customer','add_shipment','change_shipment','view_shipment','add_trackinghistory','view_trackinghistory'],'Pelanggan':['view_shipment','view_trackinghistory']}
        groups={}
        for r,codes in permissions.items():
            g,_=Group.objects.get_or_create(name=r); g.permissions.set(Permission.objects.filter(codename__in=codes)); groups[r]=g
        accounts={}
        for name,pwd,r in [('admin','ShipTrackAdmin2026!','Administrator'),('petugas','ShipTrackPetugas2026!','Petugas'),('petugas2','ShipTrackPetugas2026!','Petugas'),('pelanggan','ShipTrackPelanggan2026!','Pelanggan'),('pelanggan2','ShipTrackPelanggan2026!','Pelanggan')]:
            u,created=User.objects.get_or_create(username=name)
            if created: u.set_password(pwd); u.save(); u.groups.add(groups[r])
            elif not u.groups.filter(name=r).exists(): raise CommandError('Akun sudah ada dengan role berbeda: '+name)
            accounts[name]=u
        customers=[]
        for i in range(10):
            c,_=Customer.objects.get_or_create(name=f'Pelanggan Demo {i+1:02}',defaults={'phone':f'080000000{i:02}','address':f'Alamat simulasi blok {i+1}, Kota Demo','user':accounts[['pelanggan','pelanggan2'][i]] if i<2 else None}); customers.append(c)
        routes=[[],['received','process'],['received','process','transit'],['received','process','transit','arrived','delivered'],['received','process','transit','failed'],['received','process','transit','failed','returned'],['received'],['received','process','transit','arrived']]
        for i in range(20):
            customer=customers[i%10]; officer=accounts['petugas' if i%2==0 else 'petugas2']; day=timezone.localdate()-timedelta(days=i*4)
            s,created=Shipment.objects.get_or_create(tracking_number=f'ST-20261130-{i+1:08X}',defaults={'customer':customer,'officer':officer,'sender_name':customer.name,'sender_phone':customer.phone,'sender_address':customer.address,'recipient_name':f'Penerima Demo {i+1}','recipient_phone':f'080000001{i:02}','recipient_address':'Alamat tujuan simulasi','item_name':['Buku','Pakaian','Peralatan rumah','Aksesori'][i%4],'item_type':'Paket reguler','weight':1+i%5,'shipping_cost':15000+i*1000,'shipping_date':day,'estimated_arrival':day+timedelta(days=3)})
            if created:
                TrackingHistory.objects.create(shipment=s,changed_by=officer,status='pending',note='Paket dicatat (simulasi)')
                for status in routes[i%8]:
                    change_status(s,status,'Pembaruan demonstrasi',officer); s.refresh_from_db()
        self.stdout.write(self.style.SUCCESS('Data demonstrasi tersedia. Akun lama tidak direset.'))

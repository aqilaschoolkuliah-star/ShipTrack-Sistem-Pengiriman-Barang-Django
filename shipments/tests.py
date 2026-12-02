from datetime import timedelta
from django.test import TestCase,Client,override_settings
from django.core.management import call_command
from django.urls import reverse
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.db.models.deletion import ProtectedError
from customers.models import Customer
from .models import Shipment,TrackingHistory
from .services import change_status
from .forms import ShipmentForm
class ShipTrackTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        with override_settings(DEBUG=True):
            call_command('seed_demo',verbosity=0)
    def login(self,name='admin'):
        self.client.force_login(User.objects.get(username=name))
    def pending(self): return Shipment.objects.filter(status='pending').first()
    def data(self):
        s=self.pending(); return {k:getattr(s,k) for k in ['sender_name','sender_phone','sender_address','recipient_name','recipient_phone','recipient_address','item_name','item_type','weight','shipping_cost','shipping_date','estimated_arrival']} | {'customer':s.customer_id,'officer':s.officer_id}
    def test_t01_login(self): self.assertTrue(self.client.login(username='admin',password='ShipTrackAdmin2026!'))
    def test_t02_wrong_password(self): self.assertFalse(self.client.login(username='admin',password='wrong'))
    def test_t03_logout(self):
        self.login(); self.client.post(reverse('logout')); self.assertEqual(self.client.get('/').status_code,302)
    def test_t04_anonymous(self): self.assertEqual(self.client.get(reverse('shipments')).status_code,302)
    def test_t05_roles(self):
        self.login('petugas'); self.assertEqual(self.client.get(reverse('reports')).status_code,403); self.assertEqual(self.client.get(reverse('users')).status_code,403)
    def test_t06_customer_create(self):
        self.login(); self.client.post(reverse('customer_create'),{'name':'Uji','phone':'0800','address':'Demo'}); self.assertTrue(Customer.objects.filter(name='Uji').exists())
    def test_t07_customer_edit(self):
        self.login(); c=Customer.objects.create(name='Uji',phone='0800',address='Demo'); self.client.post(reverse('customer_edit',args=[c.pk]),{'name':'Uji edit','phone':'0800','address':'Demo'}); c.refresh_from_db(); self.assertEqual(c.name,'Uji edit')
    def test_t08_customer_delete(self):
        self.login(); c=Customer.objects.create(name='Uji',phone='0800',address='Demo'); self.client.post(reverse('customer_delete',args=[c.pk])); self.assertFalse(Customer.objects.filter(pk=c.pk).exists())
    def test_t09_shipment_create(self):
        self.login(); n=Shipment.objects.count(); self.client.post(reverse('shipment_create'),self.data()); self.assertEqual(Shipment.objects.count(),n+1); self.assertEqual(Shipment.objects.first().history.count(),1)
    def test_t10_edit(self):
        self.login(); s=self.pending(); d=self.data(); d['item_name']='Barang uji'; self.client.post(reverse('shipment_edit',args=[s.pk]),d); s.refresh_from_db(); self.assertEqual(s.item_name,'Barang uji')
    def test_t11_delete(self):
        self.login(); s=self.pending(); self.client.post(reverse('shipment_delete',args=[s.pk])); self.assertFalse(Shipment.objects.filter(pk=s.pk).exists())
    def test_t12_empty(self):
        self.login(); n=Shipment.objects.count(); self.client.post(reverse('shipment_create'),{}); self.assertEqual(Shipment.objects.count(),n)
    def test_t13_unique(self):
        self.login(); self.client.post(reverse('shipment_create'),self.data()); self.client.post(reverse('shipment_create'),self.data()); self.assertEqual(Shipment.objects.count(),Shipment.objects.values('tracking_number').distinct().count())
    def test_t14_tracking(self):
        self.login(); s=self.pending(); self.assertContains(self.client.get(reverse('tracking'),{'resi':s.tracking_number}),s.tracking_number)
    def test_t15_missing_tracking(self):
        self.login(); self.assertContains(self.client.get(reverse('tracking'),{'resi':'TIDAK-ADA'}),'Nomor resi tidak ditemukan')
    def test_t16_status(self):
        self.login('petugas'); s=self.pending(); self.client.post(reverse('shipment_status',args=[s.pk]),{'status':'received','note':'Diterima'}); s.refresh_from_db(); self.assertEqual(s.status,'received'); self.assertEqual(s.history.last().status,'received')
    def test_t17_history(self):
        s=Shipment.objects.filter(status='delivered').first(); self.assertEqual(list(s.history.values_list('status',flat=True)),['pending','received','process','transit','arrived','delivered'])
    def test_t18_dashboard(self):
        self.login(); response=self.client.get('/'); self.assertEqual(response.context['cards'][0][1],Shipment.objects.count())
    def test_t19_filter(self):
        self.login(); response=self.client.get(reverse('reports'),{'status':'pending'}); self.assertEqual(response.context['cards'][0][1],Shipment.objects.filter(status='pending').count())
    def test_t21_other_customer(self):
        self.login('pelanggan'); s=Shipment.objects.filter(customer__user__username='pelanggan2').first(); self.assertEqual(self.client.get(reverse('shipment_detail',args=[s.pk])).status_code,404); self.assertContains(self.client.get(reverse('tracking'),{'resi':s.tracking_number}),'Nomor resi tidak ditemukan')
    def test_t22_illegal(self):
        s=self.pending(); self.assertRaises(ValidationError,change_status,s,'delivered','',s.officer)
    def test_t23_delete_active(self):
        self.login(); s=Shipment.objects.filter(status='transit').first(); self.assertEqual(self.client.post(reverse('shipment_delete',args=[s.pk])).status_code,403)
    def test_protected_customer(self): self.assertRaises(ProtectedError,self.pending().customer.delete)
    def test_csrf(self):
        c=Client(enforce_csrf_checks=True); c.force_login(User.objects.get(username='admin')); self.assertEqual(c.post(reverse('shipment_delete',args=[self.pending().pk])).status_code,403)
    def test_staff_cannot_delete(self):
        self.login('petugas'); self.assertEqual(self.client.post(reverse('shipment_delete',args=[self.pending().pk])).status_code,403)
    def test_dates(self):
        d=self.data(); d['estimated_arrival']=d['shipping_date']-timedelta(days=1); self.assertFalse(ShipmentForm(d).is_valid())

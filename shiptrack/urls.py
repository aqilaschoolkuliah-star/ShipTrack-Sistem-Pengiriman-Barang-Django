from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
from accounts import views as a
from customers import views as c
from shipments import views as s
from dashboard import views as d
from tracking import views as t
from reports import views as r
urlpatterns=[path('',d.index,name='dashboard'),path('login/',LoginView.as_view(template_name='login.html'),name='login'),path('logout/',LogoutView.as_view(),name='logout'),path('pengguna/',a.users,name='users'),path('pengguna/tambah/',a.edit_user,name='user_create'),path('pengguna/<int:pk>/edit/',a.edit_user,name='user_edit'),path('pelanggan/',c.listing,name='customers'),path('pelanggan/tambah/',c.create,name='customer_create'),path('pelanggan/<int:pk>/',c.detail,name='customer_detail'),path('pelanggan/<int:pk>/edit/',c.update,name='customer_edit'),path('pelanggan/<int:pk>/hapus/',c.delete,name='customer_delete'),path('pengiriman/',s.listing,name='shipments'),path('pengiriman/tambah/',s.edit,name='shipment_create'),path('pengiriman/<int:pk>/',s.detail,name='shipment_detail'),path('pengiriman/<int:pk>/edit/',s.edit,name='shipment_edit'),path('pengiriman/<int:pk>/hapus/',s.delete,name='shipment_delete'),path('pengiriman/<int:pk>/status/',s.update_status,name='shipment_status'),path('tracking/',t.track,name='tracking'),path('riwayat/',s.listing,name='history'),path('laporan/',r.index,name='reports')]

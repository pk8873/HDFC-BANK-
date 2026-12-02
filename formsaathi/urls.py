from django.contrib import admin
from django.urls import path
from applications import views
urlpatterns = [
 path("admin/",admin.site.urls), path("",views.home,name="home"),\n path("demo/",views.demo,name="demo"),
 path("apply/",views.apply,name="apply"),
 path("application/<str:application_id>/",views.status,name="status"),
 path("receipt/<str:application_id>/",views.receipt,name="receipt"),
 path("payment/create/<str:application_id>/",views.create_payment,name="create_payment"),
 path("payment/verify/",views.verify_payment,name="verify_payment"),
]

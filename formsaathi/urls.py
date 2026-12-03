from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from applications import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("apply/", views.apply, name="apply"),
    path("submission/<uuid:application_id>/", views.status, name="status"),
    path("submission/<uuid:application_id>/receipt.pdf", views.receipt, name="receipt"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

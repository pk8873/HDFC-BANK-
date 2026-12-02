from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect
from applications import views

urlpatterns = [
    path("admin/", admin.site.urls),
    # One public entry point: candidate demo form is the front page.
    path("", views.home, name="home"),
    # Legacy links redirect to the consolidated page.
    path("demo/", lambda request: redirect("home"), name="demo"),
    path("apply/", lambda request: redirect("home"), name="apply"),
]

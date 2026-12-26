from django.urls import path

from . import views

urlpatterns = [
    path("", views.resource_list, name="resources"),
    path("add/", views.resource_add, name="resource_add"),
]

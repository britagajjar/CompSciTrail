from django.urls import path

from . import views

urlpatterns = [
    path("", views.track_list, name="tracks"),
    path("topic/<slug:slug>/", views.topic_detail, name="topic"),
    path("<slug:slug>/", views.track_detail, name="track"),
]

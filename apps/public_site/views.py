from django.shortcuts import render

from apps.curriculum.models import Category, Topic
from apps.resources.models import Resource


def home(request):
    return render(request, "home.html", {
        "categories": Category.objects.all()[:6],
        "latest": Resource.objects.filter(is_approved=True).prefetch_related("tags")[:3],
        "topic_count": Topic.objects.count(),
        "resource_count": Resource.objects.filter(is_approved=True).count(),
    })


def about(request):
    return render(request, "about.html")

from django.shortcuts import get_object_or_404, render

from .models import Category, Topic


def track_list(request):
    return render(request, "tracks.html", {"categories": Category.objects.prefetch_related("topics")})


def track_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    return render(request, "track.html", {"category": category})


def topic_detail(request, slug):
    topic = get_object_or_404(Topic.objects.select_related("category"), slug=slug)
    siblings = topic.category.topics.all()
    return render(request, "topic.html", {
        "topic": topic,
        "previous": siblings.filter(order__lt=topic.order).last(),
        "next": siblings.filter(order__gt=topic.order).first(),
    })

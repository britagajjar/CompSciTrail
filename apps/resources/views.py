from django import forms
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render

from .models import Resource


class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ["title", "url", "category", "description"]


def resource_list(request):
    query = request.GET.get("q", "").strip()
    resources = Resource.objects.filter(is_approved=True).prefetch_related("tags")
    if query:
        resources = resources.filter(
            Q(title__icontains=query) | Q(description__icontains=query) | Q(tags__name__iexact=query)
        ).distinct()
    page = Paginator(resources, 9).get_page(request.GET.get("page"))
    return render(request, "resources.html", {"page": page, "query": query})


@login_required
def resource_add(request):
    form = ResourceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        resource = form.save(commit=False)
        resource.added_by = request.user
        resource.save()
        resource.auto_tag()
        messages.success(request, "Thanks! Your resource will appear after an admin approves it.")
        return redirect("resources")
    return render(request, "form.html", {"form": form, "heading": "Share a resource", "button": "Submit"})

from django.contrib import admin

from .models import Resource, Tag

admin.site.register(Tag)


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "added_by", "is_approved", "created_at"]
    list_filter = ["is_approved", "category", "tags"]
    search_fields = ["title", "description"]
    actions = ["approve"]

    @admin.action(description="Approve selected resources")
    def approve(self, request, queryset):
        queryset.update(is_approved=True)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        if not form.instance.tags.exists():
            form.instance.auto_tag()

from django.conf import settings
from django.db import models

from .tagger import suggest_tags


class Tag(models.Model):
    name = models.CharField(max_length=40, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Resource(models.Model):
    title = models.CharField(max_length=150)
    url = models.URLField()
    description = models.TextField()
    category = models.ForeignKey("curriculum.Category", null=True, blank=True, on_delete=models.SET_NULL)
    tags = models.ManyToManyField(Tag, blank=True)
    added_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def auto_tag(self):
        for name in suggest_tags(f"{self.title} {self.description}"):
            tag, _ = Tag.objects.get_or_create(name=name)
            self.tags.add(tag)

from rest_framework import serializers, viewsets

from .models import Resource


class ResourceSerializer(serializers.ModelSerializer):
    tags = serializers.StringRelatedField(many=True)

    class Meta:
        model = Resource
        fields = ["id", "title", "url", "description", "category", "tags", "created_at"]


class ResourceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Resource.objects.filter(is_approved=True).prefetch_related("tags")
    serializer_class = ResourceSerializer

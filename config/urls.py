from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.curriculum.api import CategoryViewSet, TopicViewSet
from apps.resources.api import ResourceViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet)
router.register("topics", TopicViewSet)
router.register("resources", ResourceViewSet, basename="resource")

admin.site.site_header = "CompSciTrail Admin"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("accounts/", include("apps.accounts.urls")),
    path("resources/", include("apps.resources.urls")),
    path("tracks/", include("apps.curriculum.urls")),
    path("", include("apps.public_site.urls")),
]

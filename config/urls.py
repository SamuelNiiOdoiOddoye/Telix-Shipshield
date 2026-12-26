
from django.contrib import admin
from django.urls import include, path
from apps.projects.views import landing


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", landing, name="landing"),
    path("projects/", include("apps.projects.urls")),
    path("", include("apps.planning.urls")),
    path("accounts/", include("django.contrib.auth.urls")),
    path("integrations/", include("apps.integrations.urls")),
    path("evidence/", include("apps.evidence.urls")),
]

from django.conf import Settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(("apps.api.urls", "api"))),
]


if Settings.DEBUG:
    urlpatterns += static(Settings.MEDIA_URL, document_root=Settings.MEDIA_ROOT)

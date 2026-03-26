from django.urls import include, re_path

urlpatterns = [
    re_path(r'', include('djoser.urls')),
    re_path(r'', include('djoser.urls.jwt')),
]
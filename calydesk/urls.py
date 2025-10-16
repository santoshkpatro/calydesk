from django.urls import path, re_path, include
from django.views.generic import TemplateView
from rest_framework.routers import SimpleRouter

from calydesk.views.index import IndexView
from calydesk.api.auth.views import AuthViewSet

api_router = SimpleRouter(use_regex_path=True, trailing_slash=False)

api_router.register(r"auth", AuthViewSet, basename="auth")

urlpatterns = [
    path("api/", include(api_router.urls)),
    re_path(r"^admin/.*$", TemplateView.as_view(template_name="index.html")),
    path("", IndexView.as_view(), name="index"),
]

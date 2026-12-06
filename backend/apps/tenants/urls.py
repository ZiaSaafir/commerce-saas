from django.urls import path
from .views import PublicStorefrontView

urlpatterns = [
    path("storefront/", PublicStorefrontView.as_view(), name="public_storefront"),
]

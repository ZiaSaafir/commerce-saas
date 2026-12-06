from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import PublicStorefrontSerializer


class PublicStorefrontView(APIView):
    """
    Returns public branding & advance payment info for the resolved request.tenant.
    """
    permission_classes = [AllowAny]

    def get(self, request):
        serializer = PublicStorefrontSerializer(request.tenant)
        return Response(serializer.data)

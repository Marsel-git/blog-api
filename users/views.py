from rest_framework import generics, permissions, status
from rest_framework.response import Response

from .serializers import RegisterSerializer
from .tasks import send_welcome_email


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        try:
            send_welcome_email.delay(user.email)
        except Exception:
            pass
        return Response(serializer.data, status=status.HTTP_201_CREATED)

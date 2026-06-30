from django.core.cache import cache
from rest_framework import generics, permissions
from rest_framework.response import Response

from .models import Post
from .permissions import IsAuthorOrReadOnly
from .serializers import PostSerializer

CACHE_KEY = 'posts_list'
CACHE_TIMEOUT = 60


class PostListCreateView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        return Post.objects.select_related('author').all()

    def list(self, request, *args, **kwargs):
        cached = cache.get(CACHE_KEY)
        if cached is not None:
            return Response(cached)
        response = super().list(request, *args, **kwargs)
        cache.set(CACHE_KEY, response.data, CACHE_TIMEOUT)
        return response

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
        cache.delete(CACHE_KEY)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.select_related('author').all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def perform_update(self, serializer):
        serializer.save()
        cache.delete(CACHE_KEY)

    def perform_destroy(self, instance):
        instance.delete()
        cache.delete(CACHE_KEY)

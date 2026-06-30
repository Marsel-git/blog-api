from rest_framework import serializers

from .models import Post


class PostSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(source='author.email', read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'author', 'author_email', 'created_at', 'updated_at')
        read_only_fields = ('author', 'created_at', 'updated_at')

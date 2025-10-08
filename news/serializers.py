from rest_framework import serializers

from news.models import Post

class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.user.username')
    post_type = serializers.ReadOnlyField(source='get_post_type_display')
    class Meta:
        model = Post
        fields = '__all__'
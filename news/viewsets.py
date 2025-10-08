from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from news.models import Post
from news.serializers import PostSerializer


class PostViewSet(ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, )

    def get_queryset(self):
        queryset = super().get_queryset()
        if 'news' in self.request.path:
            return queryset.filter(post_type='NW')
        elif 'articles' in self.request.path:
            return queryset.filter(post_type='AR')
        return queryset
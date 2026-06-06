from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, get_object_or_404
from rest_framework.viewsets import ModelViewSet

from .permissions import MyIsAuthenticatedOrReadOnly,CommentAuthorPermission
from ..models import Movie,Comment
from ..serializers import MovieReadSerializer, MovieWriteSerializer
from ..serializers.movie import CommentSerializer


class MovieViewSet(ModelViewSet):

    def get_queryset(self):
        queryset = Movie.objects.select_related(
            'genre', 'director'
        ).prefetch_related('actors')

        genre_id = self.request.query_params.get('genre')
        if genre_id:
            queryset = queryset.filter(genre_id=genre_id)
        return queryset

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return MovieReadSerializer
        return MovieWriteSerializer


class CommentAPIView(ListCreateAPIView):
    # queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]


    def get_queryset(self):
        return Comment.objects.filter(movie_id=self.kwargs.get('movie_id'))

    def perform_create(self, serializer):
        movie=get_object_or_404(Movie,pk=self.kwargs.get('movie_id'))
        serializer.validated_data['user']=self.request.user
        serializer.validated_data['movie']=movie
        serializer.save()
        return serializer



class CommentRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class =CommentSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly,CommentAuthorPermission]
    lookup_url_kwarg = 'comment_id'

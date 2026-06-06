from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..models import Genre
from ..serializers import GenreSerializer
from rest_framework import permissions
from .permissions import MyIsAuthenticatedOrReadOnly

class GenreApiView(ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]

class GenreRetrieveApiView(RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]

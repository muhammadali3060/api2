from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..models import Director
from ..serializers import DirectorSerializer
from rest_framework import permissions
from .permissions import MyIsAuthenticatedOrReadOnly

class DirectorApiView(ListCreateAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]

class DirectorRetrieveApiView(RetrieveUpdateDestroyAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]
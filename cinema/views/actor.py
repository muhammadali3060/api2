from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from ..models import Actor
from ..serializers import ActorSerializer
from rest_framework import permissions
from .permissions import MyIsAuthenticatedOrReadOnly

class ActorApiView(ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]

class ActorRetrieveApiView(RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer
    permission_classes = [MyIsAuthenticatedOrReadOnly]
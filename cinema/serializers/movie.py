from ..models.movie import Movie
from rest_framework import serializers
from .actor import ActorSerializer
from .genre import GenreSerializer
from .director import DirectorSerializer
from cinema.models import Comment

class MovieReadSerializer(serializers.ModelSerializer):
    genre = GenreSerializer(read_only=True)
    director = DirectorSerializer(read_only=True)
    actors = ActorSerializer(many=True, read_only=True)
    class Meta:
        model = Movie
        fields = '__all__'

class MovieWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'
        depth = 1

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Comment
        fields='__all__'
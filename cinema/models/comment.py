from django.db import models
from .movie import Movie
from django.contrib.auth.models import User


class Comment(models.Model):
    text=models.TextField()
    create=models.DateTimeField(auto_now_add=True)
    movie=models.ForeignKey(Movie,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)


    def __str__(self):
        return self.text

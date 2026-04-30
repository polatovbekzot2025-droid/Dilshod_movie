from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=20, 
                                    null=True, blank=True)
    image = models.ImageField(upload_to='avatars/',
                              null=True, blank=True)
    def __str__(self):
        return self.username

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

class Genre(models.Model):
    genre = models.CharField(max_length=100)

    def __str__(self)->str:
        return self.genre
    
class Language(models.Model):
    language = models.CharField(max_length=100)

    def __str__(self)->str:
        return self.language

class Country(models.Model):
    country = models.CharField(max_length=100)

    def __str__(self)->str:
        return self.country
    

    
class Actor(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    bio = models.TextField()
    image = models.ImageField(upload_to='actors/')
    def __str__(self):
         return self.name
        

class Movie(models.Model):
    title = models.CharField(max_length=250)
    year = models.DateField()
    poster=models.ImageField(upload_to='films_posters/')
    trailer=models.URLField()
    film = models.FileField(upload_to='films/')
    desc = models.TextField()
    genres = models.ManyToManyField(Genre)
    languages = models.ManyToManyField(Language)
    countries = models.ManyToManyField(Country)
    action = models.ManyToManyField(Actor)
    time = models.CharField(max_length=100)

class Comment(models.Model):
    text=models.TextField(max_length=250)
    author=models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE )

    def __str__(self)->str:
        return self.text
    

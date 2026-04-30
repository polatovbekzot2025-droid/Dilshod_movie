from django.contrib import admin
from .models import CustomUser,Comment,Movie,Genre,Actor,Language,Country
# Register your models here.
admin.site.register(CustomUser)
admin.site.register(Country)
admin.site.register(Language)
admin.site.register(Comment)
admin.site.register(Genre)
admin.site.register(Movie)
admin.site.register(Actor)
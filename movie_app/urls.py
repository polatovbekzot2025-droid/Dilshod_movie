from django.contrib import admin
from django.urls import path
from . import views
from .views import actors_view,detail
urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('registraciya/',views.registration,name='reg'),
    path('logout/',views.shigiw,name='logout'),
    path('login/',views.logging_in,name='login'),
    path('actors/', actors_view, name='actors'),
    path('detail/<int:id>/', detail, name='detail')
]
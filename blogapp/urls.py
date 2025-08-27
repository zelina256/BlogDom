from django.urls import path
from . import views

urlpatterns = [
    path("", views.kryefaqja, name="home"),
    path("blog/", views.blog, name="blog"),
    path("artikulli/<slug>/", views.article, name="article"),
]

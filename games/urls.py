"""App URL configuration."""
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("game/<int:game_id>/", views.game_detail, name="game_detail"),
    path("leaderboard/", views.leaderboard, name="leaderboard"),
    path("profile/", views.profile, name="profile"),
    path("register/", views.register, name="register"),
    path("api/submit-score/", views.submit_score, name="submit_score"),
]

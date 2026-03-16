"""Admin registrations."""
from django.contrib import admin

from .models import Game, Score


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title",)


@admin.register(Score)
class ScoreAdmin(admin.ModelAdmin):
    list_display = ("user", "game", "score", "played_at")
    list_filter = ("game", "played_at")
    search_fields = ("user__username", "game__title")

"""Database models for games and scores."""
from django.conf import settings
from django.db import models


class Game(models.Model):
    """A browser-based game that can be played in the site."""
    title = models.CharField(max_length=100)
    description = models.TextField()
    embed_id = models.CharField(max_length=100, blank=True, null=True)
    image_url = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self) -> str:
        return self.title


class Score(models.Model):
    """Stores a user's score for a specific game session."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    score = models.PositiveIntegerField()
    played_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-played_at"]

    def __str__(self) -> str:
        return f"{self.user.username} - {self.game.title} - {self.score}"

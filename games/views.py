"""Views for the Online Game Platform."""
import json
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Max
from django.http import JsonResponse, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import RegisterForm
from .models import Game, Score


def home(request: HttpRequest) -> HttpResponse:
    """Home page listing all games."""
    games = Game.objects.all().order_by("title")
    return render(request, "games/home.html", {"games": games})


def game_detail(request: HttpRequest, game_id: int) -> HttpResponse:
    """Game page where the user can play a specific game."""
    game = get_object_or_404(Game, id=game_id)
    return render(request, "games/game_detail.html", {"game": game})


def leaderboard(request: HttpRequest) -> HttpResponse:
    """Leaderboard ranking users by highest score across all games."""
    top_players = (
        Score.objects.values("user__username")
        .annotate(highest_score=Max("score"))
        .order_by("-highest_score", "user__username")
    )
    return render(request, "games/leaderboard.html", {"top_players": top_players})


@login_required
def profile(request: HttpRequest) -> HttpResponse:
    """Profile page with user statistics and score history."""
    scores = Score.objects.filter(user=request.user).select_related("game")
    total_games = scores.count()
    highest_score = scores.aggregate(Max("score"))["score__max"] or 0
    return render(
        request,
        "games/profile.html",
        {
            "scores": scores,
            "total_games": total_games,
            "highest_score": highest_score,
        },
    )


def register(request: HttpRequest) -> HttpResponse:
    """User registration view."""
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome! Your account was created successfully.")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})


@require_POST
@login_required
def submit_score(request: HttpRequest) -> JsonResponse:
    """Accept score submissions from the game page."""
    try:
        payload = json.loads(request.body.decode("utf-8"))
        game_id = int(payload.get("game_id"))
        score_value = int(payload.get("score"))
    except (ValueError, json.JSONDecodeError, TypeError):
        return JsonResponse({"success": False, "error": "Invalid payload."}, status=400)

    if score_value < 0:
        return JsonResponse({"success": False, "error": "Score must be non-negative."}, status=400)

    game = get_object_or_404(Game, id=game_id)
    Score.objects.create(user=request.user, game=game, score=score_value)

    return JsonResponse({"success": True})

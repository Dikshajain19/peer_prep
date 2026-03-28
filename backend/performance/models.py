
from django.db import models
from django.conf import settings
from matches.models import Match

User = settings.AUTH_USER_MODEL


class MatchResult(models.Model):
    match = models.OneToOneField(Match, on_delete=models.CASCADE)

    player1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='p1_results')
    player2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='p2_results')

    player1_score = models.IntegerField()
    player2_score = models.IntegerField()

    winner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Match {self.match.id} Result"

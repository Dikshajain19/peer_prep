from django.db import models
from django.conf import settings
from questions.models import Question

User = settings.AUTH_USER_MODEL


class Match(models.Model):
    STATUS_CHOICES = [
        ('waiting', 'Waiting'),
        ('active', 'Active'),
        ('finished', 'Finished'),
    ]

    player1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='player1_matches')
    player2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='player2_matches', null=True, blank=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='waiting')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Match {self.id}"


class MatchQuestion(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='questions')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    def __str__(self):
        return f"Match {self.match.id} - Question {self.question.id}"


class MatchAnswer(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    selected_option = models.CharField(max_length=1)
    is_correct = models.BooleanField()

    answered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.question}"
from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Topic(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Question(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()

    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
        related_name='questions'
    )

    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)

    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # MCQ Options
    option_a = models.CharField(max_length=255, default='')
    option_b = models.CharField(max_length=255, default='')
    option_c = models.CharField(max_length=255, default='')
    option_d = models.CharField(max_length=255, default='')

    correct_option = models.CharField(
        max_length=1,
        choices=[('A','A'), ('B','B'), ('C','C'), ('D','D')],
        default='A'
    )

    def __str__(self):
        return self.title


# ✍️ Contribution Model (ADD THIS)
class Contribution(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=255)
    description = models.TextField()
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    DIFFICULTY_CHOICES = [
    ('easy', 'Easy'),
    ('medium', 'Medium'),
    ('hard', 'Hard'),
]

    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_option = models.CharField(
        max_length=1,
        choices=[('A','A'), ('B','B'), ('C','C'), ('D','D')]
    )

    status = models.CharField(
        max_length=10,
        choices=[
            ('pending', 'Pending'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected')
        ],
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

from django.db import models
from django.contrib.auth.models import User


class MoodEntry(models.Model):

    MOOD_CHOICES = [
        ('Happy', 'Happy'),
        ('Sad', 'Sad'),
        ('Anxious', 'Anxious'),
        ('Angry', 'Angry'),
        ('Calm', 'Calm'),
        ('Excited', 'Excited'),
        ('Stressed', 'Stressed'),
        ('Lonely', 'Lonely'),
        ('Confused', 'Confused'),
        ('Grateful', 'Grateful'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='mood_entries'
    )

    mood = models.CharField(
        max_length=20,
        choices=MOOD_CHOICES
    )

    reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mood}"

    class Meta:
        ordering = ['-created_at']

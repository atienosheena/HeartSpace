
from django.db import models
from django.contrib.auth.models import User


class GrowthGoal(models.Model):

    STATUS_CHOICES = [
        ('Not Started', 'Not Started'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    CATEGORY_CHOICES = [
        ('Personal Development', 'Personal Development'),
        ('Self Love', 'Self Love'),
        ('Relationships', 'Relationships'),
        ('Emotional Wellbeing', 'Emotional Wellbeing'),
        ('Communication', 'Communication'),
        ('Other', 'Other'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='growth_goals'
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Personal Development'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Not Started'
    )

    target_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']

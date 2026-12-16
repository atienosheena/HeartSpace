from django.db import models


class RelationshipResource(models.Model):

    CATEGORY_CHOICES = [
        ('Communication', 'Communication'),
        ('Trust', 'Building Trust'),
        ('Conflict Resolution', 'Conflict Resolution'),
        ('Self Love', 'Self-Love'),
        ('Emotional Wellbeing', 'Understanding Emotions'),
        ('Boundaries', 'Healthy Boundaries'),
        ('Breakups', 'Moving On After a Breakup'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    summary = models.TextField()

    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['category', 'title']
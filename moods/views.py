
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import MoodEntry


@login_required
def mood_list(request):
    moods = MoodEntry.objects.filter(user=request.user)

    return render(request, 'moods/mood_list.html', {
        'moods': moods
    })


@login_required
def add_mood(request):
    if request.method == 'POST':
        mood = request.POST.get('mood')
        reason = request.POST.get('reason')

        if mood and mood in dict(MoodEntry.MOOD_CHOICES):
            MoodEntry.objects.create(
                user=request.user,
                mood=mood,
                reason=reason
            )

            return redirect('mood_list')

    return render(request, 'moods/add_mood.html')

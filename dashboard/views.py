from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from journal.models import JournalEntry
from moods.models import MoodEntry
from growth.models import GrowthGoal
from chatbot.models import ChatSession
from resources.models import RelationshipResource


def home(request):
    return render(request, 'dashboard/home.html')


@login_required
def user_dashboard(request):

    journal_entries = JournalEntry.objects.filter(
        user=request.user
    )

    mood_entries = MoodEntry.objects.filter(
        user=request.user
    )

    growth_goals = GrowthGoal.objects.filter(
        user=request.user
    )

    chat_sessions = ChatSession.objects.filter(
        user=request.user
    )

    context = {
        'journal_count': journal_entries.count(),

        'mood_count': mood_entries.count(),

        'goal_count': growth_goals.count(),

        'completed_goals': growth_goals.filter(
            status='Completed'
        ).count(),

        'chat_count': chat_sessions.count(),

        'resource_count': RelationshipResource.objects.count(),

        'recent_journals': journal_entries[:3],

        'recent_moods': mood_entries[:3],

        'recent_goals': growth_goals[:3],
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )
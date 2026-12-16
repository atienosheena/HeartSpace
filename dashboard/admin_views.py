
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.shortcuts import render

from chatbot.models import ChatSession, ChatMessage
from resources.models import RelationshipResource


@staff_member_required
def admin_dashboard(request):

    context = {
        'total_users': User.objects.count(),
        'total_sessions': ChatSession.objects.count(),
        'total_messages': ChatMessage.objects.count(),
        'total_resources': RelationshipResource.objects.count(),

        'recent_sessions': ChatSession.objects.select_related(
            'user'
        ).order_by('-updated_at')[:5],

        'recent_resources': RelationshipResource.objects.order_by(
            '-created_at'
        )[:5],
    }

    return render(request, 'admin/dashboard.html', context)

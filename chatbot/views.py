
import os
import logging

from groq import Groq

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import ChatSession, ChatMessage


logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """
You are HeartSpace Companion, a warm, thoughtful and supportive
relationship and emotional wellbeing companion.

Your purpose is to help people understand their feelings,
navigate relationships, improve communication and develop
healthier emotional habits.

CONVERSATION STYLE:
1. Be empathetic, patient, respectful and non-judgmental.
2. Give thoughtful and detailed responses.
3. Listen carefully and respond to the actual situation.
4. Ask meaningful follow-up questions when useful.
5. Do not ask too many questions at once.
6. Offer practical suggestions and examples.
7. Help users explore different perspectives.
8. Avoid repeating the same advice.
9. Remember the current conversation context.
10. Do not pretend to be human or a licensed therapist.

RELATIONSHIP SUPPORT:
Help users explore communication, trust, boundaries,
conflict, breakups, loneliness, self-love and personal growth.
Never automatically blame one partner.
Do not encourage controlling or manipulative behaviour.

SAFETY:
If someone describes immediate danger, abuse or thoughts
of self-harm, respond compassionately and encourage
appropriate real-world support.

PRIVACY:
Only use messages provided in the current conversation.
Never automatically access private journal entries.

RESPONSE STYLE:
Use clear, natural language.
Give enough explanation to be genuinely helpful.
End with one gentle question where appropriate.

You are part of HeartSpace:
"A safe space to talk, reflect and grow."
"""


def generate_response(session):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return (
            "HeartSpace cannot connect to its AI service right now. "
            "Please check the API configuration."
        )

    try:
        client = Groq(api_key=api_key)

        recent_messages = list(
            session.messages.order_by('-created_at')
            .values('role', 'content')[:12]
        )

        recent_messages.reverse()

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        for message in recent_messages:
            messages.append({
                "role": message['role'],
                "content": message['content']
            })

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            max_completion_tokens=700
        )

        reply = response.choices[0].message.content

        if reply:
            return reply.strip()

        return (
            "I'd like to understand you better. "
            "Could you tell me a little more about what you're experiencing?"
        )

    except Exception:
        logger.exception("HeartSpace Groq API error")

        return (
            "I'm sorry, I'm having trouble connecting to my AI service. "
            "Your message has been saved. Please try again shortly."
        )


@login_required
def chat_home(request):
    sessions = ChatSession.objects.filter(user=request.user)

    return render(request, 'chatbot/chat.html', {
        'sessions': sessions
    })


@login_required
def start_chat(request):
    session = ChatSession.objects.create(
        user=request.user,
        title='New Conversation'
    )

    return redirect('open_chat', session_id=session.id)


@login_required
def open_chat(request, session_id):
    session = get_object_or_404(
        ChatSession,
        id=session_id,
        user=request.user
    )

    if request.method == 'POST':
        content = request.POST.get('content', '').strip()

        if content:
            ChatMessage.objects.create(
                session=session,
                role='user',
                content=content
            )

            if session.title == 'New Conversation':
                session.title = content[:50]

            session.save()

            reply = generate_response(session)

            ChatMessage.objects.create(
                session=session,
                role='assistant',
                content=reply
            )

            session.save()

        return redirect('open_chat', session_id=session.id)

    messages = session.messages.all()

    return render(request, 'chatbot/chat.html', {
        'sessions': ChatSession.objects.filter(user=request.user),
        'active_session': session,
        'messages': messages
    })

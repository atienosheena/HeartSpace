
from django.contrib import admin
from .models import ChatSession, ChatMessage


@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'title',
        'created_at',
        'updated_at',
    )

    search_fields = (
        'user__username',
        'user__email',
        'title',
    )

    list_filter = (
        'created_at',
        'updated_at',
    )

    ordering = ('-updated_at',)


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'session',
        'role',
        'short_content',
        'created_at',
    )

    search_fields = (
        'content',
        'session__user__username',
        'session__title',
    )

    list_filter = (
        'role',
        'created_at',
    )

    ordering = ('-created_at',)

    @admin.display(description='Message')
    def short_content(self, obj):
        return obj.content[:70]

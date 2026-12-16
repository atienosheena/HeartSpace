from django.contrib import admin
from .models import RelationshipResource


@admin.register(RelationshipResource)
class RelationshipResourceAdmin(admin.ModelAdmin):

    list_display = ('title', 'category', 'created_at')

    list_filter = ('category',)

    search_fields = ('title', 'summary', 'content')
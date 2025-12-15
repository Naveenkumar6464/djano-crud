from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('username', 'message', 'room', 'timestamp')
    list_filter = ('room', 'timestamp')
    search_fields = ('username', 'message')
    date_hierarchy = 'timestamp'

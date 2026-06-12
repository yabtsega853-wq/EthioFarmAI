from django.contrib import admin
from .models import ChatMessage

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('session_id', 'category', 'language', 'created_at')
    list_filter = ('category', 'language')
    search_fields = ('user_message', 'ai_response', 'session_id')

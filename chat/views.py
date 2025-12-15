from django.shortcuts import render
from .models import ChatMessage


def chat_room(request):
    messages = ChatMessage.objects.all().order_by('-timestamp')[:50]
    messages = reversed(messages)
    return render(request, 'chat/chat_room.html', {'messages': messages})

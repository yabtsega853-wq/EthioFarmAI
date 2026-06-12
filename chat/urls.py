from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('chat/', views.chat_view, name='chat'),
    path('api/send/', views.send_message, name='send_message'),
    path('api/clear/', views.clear_chat, name='clear_chat'),
]

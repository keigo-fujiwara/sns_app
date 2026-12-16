from django.contrib import admin

from .models import Chat, ChatRoom, Like, Post, User

admin.site.register(User)
admin.site.register(Post)
admin.site.register(ChatRoom)
admin.site.register(Chat)
admin.site.register(Like)
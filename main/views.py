from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Chat, ChatRoom, Post, User


@login_required
def home(request):
    posts = Post.objects.all()
    context = {
        "posts": posts,
    }
    return render(request, "main/home.html", context)


@login_required
def post_form(request):
    return render(request, "main/post_form.html")


@login_required
def account(request, user_id):
    return render(request, "main/account.html")


@login_required
def chat_list(request):
    return render(request, "main/chat_list.html")


@login_required
def chat_room(request, user_id):
    return render(request, "main/chat_room.html")
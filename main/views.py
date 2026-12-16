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
    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        image = request.FILES.get("image")

        if not image:
            error = "投稿には画像が必要です"
        elif not text:
            error = "投稿文を入力してください"
        elif len(text) > 200:
            error = "投稿文は200文字以内で入力してください"
        else:
            Post.objects.create(
                text=text,
                image=image,
                post_by=request.user,
            )
            return redirect("home")

    context = {
        "text": text,
        "error": error,
    }
    return render(request, "main/post_form.html", context)


@login_required
def account(request, user_id):
    account_user = get_object_or_404(User, pk=user_id)
    posts = Post.objects.filter(post_by=account_user)
    post_count = posts.count()  # 新しく追加
    context = {
        "account_user": account_user,
        "posts": posts,
        "post_count": post_count,  # 新しく追加
    }
    return render(request, "main/account.html", context)


@login_required
def chat_list(request):
    users = User.objects.exclude(pk=request.user.pk).order_by("username")
    context = {
        "users": users,
    }
    return render(request, "main/chat_list.html", context)


@login_required
def chat_room(request, user_id):
    return render(request, "main/chat_room.html")
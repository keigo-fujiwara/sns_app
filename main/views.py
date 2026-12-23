from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.loader import render_to_string
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Chat, ChatRoom, Follow, Like, Post, User


@login_required
def home(request):
    posts = Post.objects.annotate(like_count=Count("likes"))
    liked_post_ids = Like.objects.filter(like_by=request.user).values_list(
        "like_to_id", flat=True
    )
    sort = request.GET.get("sort", "new")
    if sort == "popular":
        posts = posts.order_by("-like_count", "-post_at")
    else:
        sort = "new"
        posts = posts.order_by("-post_at")

    posts = posts[:10]

    context = {
        "posts": posts,
        "liked_post_ids": liked_post_ids,
        "sort": sort,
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
    posts = Post.objects.filter(post_by=account_user).annotate(
        like_count=Count("likes")
    )
    post_count = posts.count()
    is_following = Follow.objects.filter(
        follow_by=request.user, follow_to=account_user
    ).exists()

    sort = request.GET.get("sort", "new")
    if sort == "popular":
        posts = posts.order_by("-like_count", "-post_at")
    elif sort == "week":
        # 今から 7 日前の日時
        one_week_ago = timezone.now() - timedelta(days=7)
        posts = posts.filter(post_at__gte=one_week_ago).order_by(
            "-like_count", "-post_at"
        )
    elif sort == "trend":
        # 今から 1 日前の日時
        one_day_ago = timezone.now() - timedelta(days=1)
        posts = posts.annotate(
            recent_like_count=Count(
                "likes",
                filter=Q(likes__liked_at__gte=one_day_ago),
            )
        ).order_by("-recent_like_count", "-post_at")
    elif sort == "old":
        posts = posts.order_by("post_at")
    else:
        sort = "new"
        posts = posts.order_by("-post_at")

    context = {
        "account_user": account_user,
        "posts": posts,
        "post_count": post_count,
        "is_following": is_following, 
        "sort": sort,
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
    chat_partner = get_object_or_404(User, pk=user_id)

    # 自分自身とのチャットルームは作らない
    if chat_partner == request.user:
        return redirect("chat_list")

    # ChatRoom の制約に合わせて、id の小さい方を user1 にする
    user1_id, user2_id = sorted([request.user.pk, chat_partner.pk])
    # チャットルームがあれば取得し、なければ作成する
    room, created = ChatRoom.objects.get_or_create(
        user1_id=user1_id,
        user2_id=user2_id,
    )

    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()

        if not text:
            error = "チャットを入力してください"
        elif len(text) > 500:
            error = "チャットが長すぎます"
        else:
            Chat.objects.create(
                content=text,
                room=room,
                sent_by=request.user,
            )
            return redirect("chat_room", user_id=chat_partner.pk)

    chats = room.chats.all()

    context = {
        "chat_partner": chat_partner,
        "chats": chats,
        "text": text,
        "error": error,
    }
    return render(request, "main/chat_room.html", context)


@require_POST
@login_required
def like(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    likes = Like.objects.filter(like_by=request.user, like_to=post)
    if likes.exists():
        likes.delete()
        is_liked = False
    else:
        Like.objects.create(like_by=request.user, like_to=post)
        is_liked = True

    # JavaScript（fetch）から送られてきた場合に JSON で結果を返す部分を追加
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_liked": is_liked,
                "like_count": post.likes.count(),
            }
        )
    return redirect("home")


@require_POST
@login_required
def follow(request, user_id):
    account_user = get_object_or_404(User, pk=user_id)
    is_following = False 
    if account_user != request.user:
        follows = Follow.objects.filter(follow_by=request.user, follow_to=account_user)
        if follows.exists():
            follows.delete()
            is_following = False
        else:
            Follow.objects.create(follow_by=request.user, follow_to=account_user)
            is_following = True

    # JavaScript（fetch）から送られてきた場合に JSON で結果を返す部分を追加
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_following": is_following,
                "follower_count": account_user.followers.count(),
            }
        )
    return redirect("account", user_id=account_user.pk)


@login_required
def new_post_count(request, post_id):
    count = Post.objects.filter(pk__gt=post_id).count()
    return JsonResponse({"count": count})


# ここから post_list 関数を追加
@login_required
def post_list(request):
    # ?offset=10 なら、11 件目から 10 件を取得する
    offset = int(request.GET.get("offset", "0"))
    posts = Post.objects.all()[offset : offset + 10]
    liked_post_ids = Like.objects.filter(like_by=request.user).values_list(
        "like_to_id", flat=True
    )

    # 投稿 1 件ずつ HTML を作り、つなげる
    html = ""
    for post in posts:
        html += render_to_string(
            "main/post_card.html",
            {
                "post": post,
                "liked_post_ids": liked_post_ids,
            },
            request=request,
        )

    return JsonResponse(
        {
            "html": html,
            "has_more": Post.objects.count() > offset + 10,
        }
    )
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass


class Post(models.Model):
    text = models.TextField(
        verbose_name="本文",
        max_length=200,
    )
    image = models.ImageField(
        verbose_name="投稿画像",
        upload_to="posts/",
    )
    post_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    post_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-post_at"]


class ChatRoom(models.Model):
    user1 = models.ForeignKey(
        User,
        verbose_name="ユーザー 1",
        on_delete=models.CASCADE,
        related_name="chat_rooms_as_user1",
    )
    user2 = models.ForeignKey(
        User,
        verbose_name="ユーザー 2",
        on_delete=models.CASCADE,
        related_name="chat_rooms_as_user2",
    )

    class Meta:
        constraints = [
            # 同じ 2 人のチャットルームを重複して作らない
            models.UniqueConstraint(
                fields=["user1", "user2"],
                name="unique_chat_room",
            ),
            # user1 の id は必ず user2 の id より小さくする
            models.CheckConstraint(
                check=models.Q(user1__lt=models.F("user2")),
                name="ordered_chat_room_users",
            ),
        ]


class Chat(models.Model):
    content = models.TextField(
        max_length=500,
    )
    chat_at = models.DateTimeField(
        auto_now_add=True,
    )
    room = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE,
        related_name="chats",
    )
    sent_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )

    class Meta:
        ordering = ["chat_at"]


class Like(models.Model):
    like_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    like_to = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    # いいねした日時のフィールドを追加
    liked_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        constraints = [
            # 同じ投稿に 2 回以上いいねできないようにする
            models.UniqueConstraint(
                fields=["like_by", "like_to"],
                name="unique_like",
            ),
        ]


class Follow(models.Model):
    follow_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="following",
    )
    follow_to = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="followers",
    )

    class Meta:
        constraints = [
            # 同じユーザーを 2 回以上フォローできないようにする
            models.UniqueConstraint(
                fields=["follow_by", "follow_to"],
                name="unique_follow",
            ),
            # 自分自身をフォローできないようにする
            models.CheckConstraint(
                check=~models.Q(follow_by=models.F("follow_to")),
                name="prevent_self_follow",
            ),
        ]
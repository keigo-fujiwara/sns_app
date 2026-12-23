from django.urls import path

from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
    path("post/", views.post_form, name="post_form"),
    path("account/<int:user_id>/", views.account, name="account"),
    path("chat_list/", views.chat_list, name="chat_list"),
    path("chat_room/<int:user_id>/", views.chat_room, name="chat_room"),
    path("post/<int:post_id>/like/", views.like, name="like"),
    path("account/<int:user_id>/follow/", views.follow, name="follow"),
    path("new_post_count/<int:post_id>/", views.new_post_count, name="new_post_count"), 
    path("home/posts/", views.post_list, name="post_list"), 
]

from django.urls import path
from .views import home, CreatePostView, PostListView, UpdatePostView, DeletePostView

urlpatterns = [
    path('', home, name='home'),
    path('create/', CreatePostView, name='post_create'),
    path('posts/', PostListView, name='post_list'),
    path('posts/update/<int:post_id>/', UpdatePostView, name='update_post'),
    path('posts/delete/<int:post_id>/', DeletePostView, name='delete_post'),

]
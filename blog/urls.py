from django.urls import path

from .views import (
  PostListView, 
  PostDetailView, 
  PostCreateView, 
  PostUpdateView, 
  PostDeleteView
)
from .views import CommentCreateView, CommentUpdateView, CommentDeleteView

urlpatterns = [
  path('', PostListView.as_view(), name = 'post_list'),
  path('post/<int:pk>/', PostDetailView.as_view(), name = 'post_detail'), 
  path('post/new/', PostCreateView.as_view(), name = 'post_create'), 
  path('post/<int:pk>/edit/', PostUpdateView.as_view(), name = 'post_update'),
  path('post/<int:pk>/delete/', PostDeleteView.as_view(), name = 'post_delete'), 
  path('post/<int:post_pk>/comment/new/', CommentCreateView.as_view(), name = 'comment_create'), 
  path('comment/<int:pk>/edit/', CommentUpdateView.as_view(), name = 'comment_update'), 
  path('comment/<int:pk>/delete/', CommentDeleteView.as_view(), name = 'comment_delete')
]
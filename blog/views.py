from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy

from .models import Post, Comment

class PostListView(ListView): 
  model = Post
  template_name = 'blog/post_list.html'
  context_object_name = 'posts'
  ordering = ['-created_at']

class PostDetailView(DetailView): 
  model = Post
  template_name = 'blog/post_detail.html'
  context_object_name = 'post'

class PostCreateView(LoginRequiredMixin, CreateView): 
  model = Post
  template_name = 'blog/post_form.html'
  fields = ['title', 'content']

  def form_valid(self, form): 
    form.instance.author = self.request.user
    return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView): 
  model = Post
  template_name = 'blog/post_form.html'
  context_object_name = 'post'
  fields = ['title', 'content']

  def test_func(self): 
    post = self.get_object()
    return self.request.user == post.author
  
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView): 
  model = Post
  template_name = 'blog/post_delete.html'
  context_object_name = 'post'
  success_url = reverse_lazy('post_list')

  def test_func(self): 
    post = self.get_object()
    return self.request.user == post.author

class CommentCreateView(LoginRequiredMixin, CreateView): 
  model = Comment
  template_name = 'blog/comment_form.html'
  fields = ['content']

  def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    context['post'] = Post.objects.get(pk = self.kwargs['post_pk'])
    return context

  def form_valid(self, form): 
    form.instance.author = self.request.user
    form.instance.post_id = self.kwargs['post_pk']
    return super().form_valid(form)

class CommentUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView): 
  model = Comment
  template_name = 'blog/comment_form.html'
  context_object_name = 'comment'
  fields = ['content']

  def test_func(self): 
    comment = self.get_object()
    return self.request.user == comment.author

class CommentDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView): 
  model = Comment
  template_name = 'blog/comment_delete.html'
  context_object_name = 'comment'
  success_url = reverse_lazy('post_list')

  def test_func(self): 
    comment = self.get_object()
    return self.request.user == comment.author
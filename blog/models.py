from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse

class Post(models.Model): 
  title = models.CharField(max_length = 200)
  content = models.TextField()
  created_at = models.DateField(auto_now_add = True)
  updated_at = models.DateField(auto_now = True)
  author = models.ForeignKey(get_user_model(), on_delete = models.CASCADE, related_name = 'posts')

  def __str__(self): 
    return f'{self.title}'
  
  def get_absolute_url(self): 
    return reverse('post_detail', kwargs = {'pk': self.pk})

class Comment(models.Model): 
  content = models.TextField()
  created_at = models.DateField(auto_now_add = True)
  updated_at = models.DateField(auto_now = True)
  author = models.ForeignKey(get_user_model(), on_delete = models.CASCADE, related_name = 'comments')
  post = models.ForeignKey(Post, on_delete = models.CASCADE, related_name = 'comments')

  def __str__(self): 
    return f'{self.author} - {self.post}'
  
  def get_absolute_url(self): 
    return reverse('post_detail', kwargs = {'pk': self.post.pk})
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Post, Comment

class BlogTests(TestCase):
  def setUp(self): 
    User = get_user_model()
    self.user = User.objects.create_user(
      username = 'user_test',
      email = 'user.test@correo.com',
      password = 'testpass'
    )

    self.post = Post.objects.create(
      title = 'Test title',
      content = 'Test content',
      author = self.user,
    )

    self.comment = Comment.objects.create(
      content = 'Test comment',
      author = self.user,
      post = self.post,
    )

  def test_post_representation(self): 
    post = Post(title = 'Test title')
    self.assertEqual(str(post), 'Test title')

  def test_post_list_view(self): 
    res = self.client.get(reverse('post_list'))
    self.assertEqual(res.status_code, 200)
    self.assertTemplateUsed(res, 'blog/post_list.html')
  
  def test_post_detail_view(self): 
    res = self.client.get(reverse('post_detail', kwargs = {'pk': 1}))
    self.assertEqual(res.status_code, 200)
    self.assertTemplateUsed(res, 'blog/post_detail.html')

  def test_post_create_view(self): 
    self.client.login(
      username = 'user_test', 
      password = 'testpass'
    )
    res = self.client.post(reverse('post_create'), {
      'title': 'New title', 
      'content': 'New content'
    })
    self.assertEqual(res.status_code, 302)
    self.assertEqual(Post.objects.count(), 2)
    self.assertRedirects(res, reverse('post_detail', kwargs = {'pk': 2}))
  
  def test_post_update_view(self): 
    self.client.login(
      username = 'user_test', 
      password = 'testpass'
    )
    res = self.client.post(reverse('post_update', kwargs = {'pk': 1}), {
      'title': 'Updated title', 
      'content': 'Updated content'
    })
    self.assertEqual(res.status_code, 302)
    self.assertRedirects(res, reverse('post_detail', kwargs = {'pk': 1}))
  
  def test_post_delete_view(self): 
    self.client.login(
      username = 'user_test', 
      password = 'testpass'
    )
    res = self.client.post(reverse('post_delete', kwargs = {'pk': 1}))
    self.assertEqual(res.status_code, 302)
    self.assertRedirects(res, reverse('post_list'))
  
  def test_comment_create_view(self):
    self.client.login(
      username = 'user_test', 
      password = 'testpass'
    )
    res = self.client.post(reverse('comment_create', kwargs = {'post_pk': 1}), {
      'content': 'Comment content'
    })
    self.assertEqual(res.status_code, 302)
    self.assertEqual(self.post.comments.count(), 2)
    self.assertRedirects(res, reverse('post_detail', kwargs = {'pk': 1})) 
  
  def test_comment_update_view(self): 
    self.client.login(
      username = 'user_test', 
      password = 'testpass'
    )
    res = self.client.post(reverse('comment_update', kwargs = {'pk': 1}), {
      'content': 'Updated comment content'
    })
    self.assertEqual(res.status_code, 302)
    self.assertRedirects(res, reverse('post_detail', kwargs = {'pk': 1}))

  def test_comment_delete_view(self): 
    self.client.login(
      username = 'user_test', 
      password = 'testpass'
    )
    res = self.client.post(reverse('comment_delete', kwargs = {'pk': 1}))
    self.assertEqual(res.status_code, 302)
    self.assertRedirects(res, reverse('post_list'))
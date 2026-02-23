from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

class UsersTests(TestCase): 
  def setUp(self): 
    User = get_user_model()
    self.user = User.objects.create_user(
      username = 'test_user', 
      email = 'test.user@correo.com', 
      password = 'testpass'
    )
  
  def test_user_representation(self): 
    user = self.user
    self.assertEqual(str(user), 'test_user')

  def test_login_view(self): 
    res = self.client.post(reverse('login'), {
      'username': 'test_user', 
      'password': 'testpass'
    })
    self.assertEqual(res.status_code, 302)
    self.assertRedirects(res, reverse('post_list'))
    self.assertTrue(res.wsgi_request.user.is_authenticated)

  def test_signup_view(self): 
    User = get_user_model()
    res = self.client.post(reverse('signup'), {
      'username': 'new_user', 
      'email': 'new.user@correo.com', 
      'password1': 'newpass.', 
      'password2': 'newpass.'
    })
    self.assertEqual(res.status_code, 302)
    self.assertEqual(User.objects.count(), 2)
    self.assertRedirects(res, reverse('login'))
from django.db import models
from django.contrib.auth.models import AbstractUser

class Author(AbstractUser): 
  job_title = models.CharField(max_length = 100, blank = True)
  created_at = models.DateField(auto_now_add = True)
  updated_at = models.DateField(auto_now = True)

  def __str__(self): 
    return f'{self.username}'
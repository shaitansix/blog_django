from django.contrib.auth.forms import UserCreationForm, UserChangeForm

from .models import Author

class AuthorCreationForm(UserCreationForm): 
  class Meta: 
    model = Author
    fields = ['username', 'email', 'password1', 'password2']

class AuthorChangeForm(UserChangeForm): 
  class Meta: 
    model = Author
    fields = ['username', 'email']
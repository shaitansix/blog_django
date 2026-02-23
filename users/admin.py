from django.contrib import admin

from .forms import AuthorCreationForm, AuthorChangeForm
from .models import Author

class AuthorAdmin(admin.ModelAdmin): 
  add_form = AuthorCreationForm
  form = AuthorChangeForm
  model = Author
  list_display = ['username', 'email', 'created_at', 'updated_at']

admin.site.register(Author, AuthorAdmin)
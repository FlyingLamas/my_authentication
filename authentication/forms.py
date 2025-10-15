from django import forms
from django.contrib.auth import get_user_model
from .models import Profile

User = get_user_model()
# In Django, using get_user_model() is considered best practice because it always returns 
# the active user model in the project, whether it’s the default User model or a custom 
# one defined via AUTH_USER_MODEL in settings.py. If you directly import User from 
# django.contrib.auth.models, your code will break if the project later switches to a 
# custom user model, which is very common in real-world applications where extra fields 
# like phone number or profile picture are needed. So, in industry, developers almost 
# always use get_user_model() to keep the codebase flexible and future-proof.


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User    # We are inheriting from this class either default one or custome made
        fields = ["username", "email", "first_name", "last_name"]
        # These are the fields named as email, etc but in final webpage it is Email address
        # Because the full name is the verbose name saved in django. Defined internally in django.  


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["image", "bio"]



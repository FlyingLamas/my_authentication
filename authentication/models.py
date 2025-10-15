from django.db import models

# Create your models here.

from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    image = models.ImageField(default = "default.jpg", upload_to = "profile_pics")  
    
    # ImageField stores the reference to the uploaded Image.
    # Uploaded files are saved under MEDIA_ROOT/"profile_pics/<filename>"
    
    # upload_to="profile_pics" →
    # This defines the subdirectory inside your MEDIA_ROOT where uploaded files will be stored.
    # Example: if your MEDIA_ROOT is media/, then an uploaded file will go to media/profile_pics/filename.jpg.
    # Django will automatically manage the path for each upload.

    bio = models.TextField(max_length = 500, blank = True)
    role = models.CharField(max_length = 20, choices = [
        ("admin", "Admin"),
        ("manager", "Manager"),
        ("user", "User")
        ],
        default = "user"
    )

    def __str__(self):
        return f"{self.user.username} Profile"
        # We are writing self.user.username and not self.username, because Profile model does not have a username field. 
        # But the User model which we have made a one to one relationship with has a username field. 
        # Thus self.user.username



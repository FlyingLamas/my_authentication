# Purpose of this file and above code
# Automatically create a Profile for every new User.
# Automatically save the Profile whenever the linked User is saved.
# This automates boilerplate and guarantees each user has a profile object you can rely on elsewhere in your code.


from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile


@receiver(post_save, sender = User)
def create_profile(sender, instance, created, **kwargs):
    # sender - the model class that sent the signal (here User)
    # instance - the actual user instance that was saved
    # created - a boolean that is true only if this save created a new object
    # **kwargs - extra data that django may pass, inlcuded for compatibility
    if created:
        Profile.objects.create(user = instance)

@receiver(post_save, sender = User)
def save_profile(sender, instance, **kwargs):
    instance.profile.save()



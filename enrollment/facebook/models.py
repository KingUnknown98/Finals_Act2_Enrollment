from django.conf import settings
from django.db import models


class FacebookProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='facebook_profile',
        blank=True,
        null=True,
    )
    bio = models.CharField(max_length=160, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    full_name = models.CharField(max_length=120, default='Awin Ocab')
    intro = models.CharField(
        max_length=240,
        default='Coffee enthusiast, weekend traveler, and curious by nature.',
    )
    location = models.CharField(max_length=120, default='Pitpiwpiwwiwiw, Pilipipines')
    workplace = models.CharField(max_length=120, default='Bahay lang')
    education = models.CharField(max_length=120, default='Dalubhasaan ng Lungsod ng Lucena')
    friends_count = models.PositiveIntegerField(default=1284)
    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
    )

    def __str__(self):
        return self.display_name

    @property
    def display_name(self):
        if self.user_id:
            return self.user.get_full_name() or self.user.username
        return self.full_name

    @property
    def intro_text(self):
        return self.bio or self.intro

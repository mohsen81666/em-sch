
from django.db import models


class VideoPlaylist(models.Model):
    id: int

    slug = models.SlugField(max_length=220, unique=True, blank=True)
    title = models.CharField(max_length=200, unique=True, blank=False)
    description = models.TextField(blank=True)
    thumbnail = models.ImageField(
        upload_to='static/images/playlists/',
        blank=True,
        null=True
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Playlist'
        verbose_name_plural = 'Playlists'

    def __str__(self):
        return self.title


class Video(models.Model):
    id: int
    playlist = models.ForeignKey(
        VideoPlaylist,
        on_delete=models.CASCADE,
        related_name='videos'
    )
    title = models.CharField(max_length=200, unique=True, blank=False)
    video_hash = models.CharField(max_length=50, unique=True, blank=False)
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['position', 'id']
        verbose_name = 'Playlist Video'
        verbose_name_plural = 'Playlist Videos'

    def __str__(self):
        return self.title

    @property
    def embed_url(self):
        return (
            f'https://www.aparat.com/video/video/embed/'
            f'videohash/{self.video_hash}/vt/frame'
        )

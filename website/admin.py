from django.contrib import admin
from .models import VideoPlaylist, Video


class VideoInline(admin.TabularInline):
    model = Video
    extra = 1
    ordering = ['position']


@admin.register(VideoPlaylist)
class VideoPlaylistAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']

    inlines = [VideoInline]


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'playlist', 'position']
    list_filter = ['playlist']
    search_fields = ['title', 'video_hash']
    ordering = ['playlist', 'position']
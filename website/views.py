from django.shortcuts import render, get_object_or_404
from .models import VideoPlaylist


def home(request):
    return render(request, 'pages/home.html')


def educators(request):
    return render(request, 'pages/educators.html')


def honors(request):
    return render(request, 'pages/honors.html')


def gallery(request):
    return render(request, 'pages/gallery.html')


def videos(request):
    playlists = (VideoPlaylist.objects
        .filter(is_active = True)
        .all()
    )

    context = {
        'playlists': playlists,
    }

    return render(
        request,
        'pages/videos.html',
        context
    )


def video_playlist(request, slug):

    playlist = get_object_or_404(
        VideoPlaylist.objects.prefetch_related('videos'),
        slug = slug,
        is_active = True
    )

    videos = list(playlist.videos.all()) # type: ignore

    selected_video = videos[0] if videos else None

    # Allow selecting another video using ?video=ID
    video_id = request.GET.get('video')

    if video_id:
        selected_video = next(
            (v for v in videos if str(v.id) == video_id),
            selected_video
        )

    context = {
        'playlist': playlist,
        'videos': videos,
        'selected_video': selected_video,
    }

    return render(
        request,
        'pages/video_playlist.html',
        context
    )


def contact(request):
    return render(request, 'pages/contact.html')
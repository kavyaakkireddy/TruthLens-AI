
import os

def identify_media(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    image_formats = [".jpg", ".jpeg", ".png", ".webp"]
    video_formats = [".mp4", ".avi", ".mov", ".mkv"]
    audio_formats = [".mp3", ".wav", ".aac", ".m4a"]

    if extension in image_formats:
        return "image"

    elif extension in video_formats:
        return "video"

    elif extension in audio_formats:
        return "audio"

    else:
        return "unsupported"

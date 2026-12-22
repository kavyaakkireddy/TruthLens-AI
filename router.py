import os

def identify_media(file_path):
    extension = os.path.splitext(file_path)[1].lower()

    if extension in [".jpg", ".jpeg", ".png", ".webp"]:
        return "image"
    elif extension in [".mp4", ".avi", ".mov", ".mkv"]:
        return "video"
    elif extension in [".mp3", ".wav", ".aac", ".m4a"]:
        return "audio"
    else:
        return "unsupported"
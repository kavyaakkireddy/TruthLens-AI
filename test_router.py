
from router import identify_media

print("Image:", identify_media("photo.jpg"))
print("Video:", identify_media("clip.mp4"))
print("Audio:", identify_media("voice.mp3"))
print("Other:", identify_media("document.pdf"))


from router import identify_media

def analyze_media(file_path):
    media_type = identify_media(file_path)

    print(f"Media detected: {media_type}")

    if media_type == "unsupported":
        return {
            "status": "error",
            "label": "inconclusive",
            "confidence": None,
            "findings": "Unsupported file format."
        }

    return {
        "status": "waiting",
        "media_type": media_type,
        "label": "inconclusive",
        "confidence": None,
        "findings": "Detection agent is not connected yet."
    }

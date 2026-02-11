import os
from dotenv import load_dotenv

def file_check(filepath):
    """
    File existence check funtion. It checks if the file past in the argument exist in the path
    """
    if not os.path.exists(filepath):
        print(f"File {filepath} did not exist in the path")
        return None
    else:
        return filepath

def api_key_check():
    """
    Validate api keys
    """
    load_dotenv()
    api_key = os.getenv("API_KEY")
    if not api_key:
        print("API key not found. Create a .env file with API_KEY=your-key")
        return None
    else:
        return api_key
    
def media_type_check(media_path):
    """
    Check the media type pass in the argument
    """
    media_list = {
    "jpg": "image/jpeg", 
    "png": "image/png",
    "webp": "image/webp"}

    ext = os.path.splitext(media_path)[1].lower().lstrip(".")
    media_type =  media_list.get(ext, "unknown")

    if media_type == "unknown":
        print("Unsupported file type. Use jpg, png, or webp.")
        return None
    else:
        return media_type


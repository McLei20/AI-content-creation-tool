"""
YOUR FIRST API CALL - Learning the Anatomy
==========================================
This script teaches you how API calls work by making a real request to Claude.

BEFORE RUNNING:
1. Install the requests library: pip install requests
2. Replace 'your-api-key-here' with your actual Anthropic API key
"""

import requests  # Library for making HTTP requests (pip install requests)
import json      # Library for working with JSON data
import base64
import os
import argparse
from dotenv import load_dotenv



parser = argparse.ArgumentParser(description="Api call file")
parser.add_argument("image_path", help="Image filepath")
parser.add_argument("prompt", help="Prompt for the llm")
parser.add_argument("output_filename", nargs="?", default="response.txt", help="LLM response output file")

args = parser.parse_args()

image_path = args.image_path
prompt = args.prompt
output_filename = args.output_filename

media_list = {
    "jpg": "image/jpeg", 
    "png": "image/png",
    "webp": "image/webp"}

ext = os.path.splitext(image_path)[1].lower().lstrip(".")
media_type = media_list.get(ext, "unknown")

# Check if file's exist
if not os.path.exists(image_path):
    print("Image file does not exist in the path")
    exit()

# Verifies image extension is valid
if media_type == "unknown":
    print("Unsupported file type. Use jpg, png, or webp.")
    exit()

# Verify api key exist
load_dotenv()
if not os.getenv("API_KEY"):
    print("API key not found. Create a .env file with API_KEY=your-key")
    exit()

def encode_image(filepath):
    with open(filepath, "rb") as file:
        content = file.read()
        encode = base64.b64encode(content)
        decode = encode.decode("utf-8")

    return decode
BASE64_IMAGE_DATA = encode_image(image_path)

# =============================================================================
# PART 1: THE API KEY
# =============================================================================
# Your API key is like a password that identifies YOU to the service.
# NEVER share this or commit it to GitHub!
#
# Where to find your Anthropic key: https://console.anthropic.com/settings/keys
api_key = os.getenv("API_KEY")  # Replace with your actual key

# =============================================================================
# PART 2: THE ENDPOINT (URL)
# =============================================================================
# This is the "address" where we send our request.
# Different endpoints do different things:
#   - /messages = chat with Claude
#   - /complete = older completion API
# 
# Think of it like: https://restaurant.com/order vs /menu vs /reservation

API_URL = "https://api.anthropic.com/v1/messages"

# =============================================================================
# PART 3: THE HEADERS
# =============================================================================
# Headers are metadata about your request. They tell the server:
#   - Who you are (API key)
#   - What format you're sending (JSON)
#   - What version of the API you want

headers = {
    "x-api-key": api_key,              # Your ID badge - proves you're allowed in
    "content-type": "application/json", # "I'm sending you JSON data"
    "anthropic-version": "2023-06-01"   # Which version of the API to use
}

# =============================================================================
# PART 4: THE BODY (PAYLOAD)
# =============================================================================
# This is the actual data you're sending. For Claude, it includes:
#   - model: which AI model to use
#   - max_tokens: limit on response length
#   - messages: the conversation
payload = {
    "model": "claude-sonnet-4-20250514",  # The AI model
    "max_tokens": 1024,                       # Max words in response
    "messages": [
        {
            "role": "user", # Who's speaking (user or assistant)
            "content":[
                {
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": media_type,
                    "data": BASE64_IMAGE_DATA
                }
            },
            {
                "type": "text",
                "text": prompt
                }
            ]
        }
    ]
}


# =============================================================================
# PART 5: MAKING THE REQUEST
# =============================================================================
# Now we put it all together and send it!

def make_api_call():
    print(" Sending request to Claude API...")
    print(f"   URL: {API_URL}")
    print(f"   Method: POST (because we're SENDING data)\n")
    
    # This is where the magic happens - we POST our data to the API
    response = requests.post(
        url=API_URL,        # Where to send it
        headers=headers,    # Our credentials and metadata
        json=payload        # The actual data (auto-converts dict to JSON)
    )
    
    # ==========================================================================
    # PART 6: HANDLING THE RESPONSE
    # ==========================================================================
    # The server sends back:
    #   - status_code: did it work? (200 = success, 400/500 = error)
    #   - json(): the actual response data
    
    print(f" Response received!")
    print(f"   Status code: {response.status_code}")
    
    if response.status_code == 200:
        # Success! Parse the JSON response
        result = response.json()
        
        # The response has a specific structure - let's dig into it
        # result["content"] is a list, we want the first item's text
        ai_message = result["content"][0]["text"]

        # Apply response file name
        output_file = output_filename
        
        
        with open(output_file, "w") as file:
            file.write(ai_message)
        print(f"Response saved to {output_file}")
        
        print(f"\n✅ SUCCESS! Claude says:\n")
        print(f"   {ai_message}")
        
        # Bonus: show the full response structure (for learning)
        print(f"\n📦 Full response structure (for learning):")
        print(json.dumps(result, indent=2))
        
        
    else:
        # Something went wrong
        print(f"\n❌ ERROR!")
        print(f"   {response.text}")
        
        # Common errors:
        # 401 = Bad API key
        # 429 = Too many requests (rate limited)
        # 400 = Bad request (check your payload)

# =============================================================================
# PART 7: RUN IT
# =============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("ANATOMY OF AN API CALL")
    print("=" * 60 + "\n")
    make_api_call()

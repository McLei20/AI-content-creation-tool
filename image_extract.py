import base64

def encode_image(filepath):
    with open(filepath, "rb") as file:
        content = file.read()
        result = base64.b64encode(content)

    return result
    

print(encode_image(f"C:/Users/admin/OneDrive/Pictures/spenser-sembrat-M2CHE5EDmo8-unsplash.jpg"))
import base64

def encode_image(filepath):
    with open(filepath, "rb") as file:
        content = file.read()
        encode = base64.b64encode(content)
        decode = encode.decode()

    return decode
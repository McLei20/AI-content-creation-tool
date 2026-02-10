import base64

data = b"hello"
encoded = base64.b64encode(data)
print(type(encoded))
print(encoded)
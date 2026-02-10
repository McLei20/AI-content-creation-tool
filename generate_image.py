import replicate
import requests
import time
import sys
from dotenv import load_dotenv
import base64

# able to load .env file
load_dotenv()
timestamp = int(time.time())


if len(sys.argv) == 2:
    input_file=sys.argv[1]
    
elif len(sys.argv) == 3:
    input_file=sys.argv[1]
    with open(sys.argv[2], "rb") as file:
        image = file.read()
        encode = base64.b64encode(image)
        decode = encode.decode("utf-8")

else:
    input_file="output.txt"



with open(input_file, "r") as file:
    prompt=file.read()

model_input = {
    "prompt": prompt
}

if len(sys.argv) == 3:
    model_input["input_image"] = open(sys.argv[2], "rb")


output=replicate.run(
    "black-forest-labs/flux-2-pro",
    input=model_input
)

response=requests.get(output)
filename=f"generated_image_{timestamp}.png"



with open(filename, "wb") as file:
    file.write(response.content)

print(f"Image saved to {filename}")
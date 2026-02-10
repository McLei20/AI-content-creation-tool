import replicate
import requests
import time
from dotenv import load_dotenv
import argparse
import os

# able to load .env file
load_dotenv()
timestamp = int(time.time())

# checks if file path is pass in the argument
parser = argparse.ArgumentParser(description="Image generator file")
parser.add_argument("output", help="output filename")
parser.add_argument("filepath", nargs = "?", help="image filepath")

args = parser.parse_args()

with open(args.output, "r") as file:
    prompt=file.read()

model_input = {
    "prompt": prompt
}


if args.filepath:
    if not os.path.exists(args.filepath):
        print("Image does not exist in the file path")

    else:    
        model_input["input_image"] = open(args.filepath, "rb")


output=replicate.run(
    "black-forest-labs/flux-2-pro",
    input=model_input
)

response=requests.get(output)
filename=f"generated_image_{timestamp}.png"



with open(filename, "wb") as file:
    file.write(response.content)

print(f"Image saved to {filename}")
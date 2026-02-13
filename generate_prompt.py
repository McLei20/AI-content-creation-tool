import json
import argparse
from generate_image import run_replicate
import requests
import time

timestamp = int(time.time())

parser = argparse.ArgumentParser(description="AI model prompt generator")
parser.add_argument("character", help="prompt character")
parser.add_argument("templates", help="prompt template")

args = parser.parse_args()

with open("character.json", "r") as file:
    character = json.load(file)

with open("templates.json", "r") as file:
    templates = json.load(file)

character_prompt = character[args.character].values()
templates_prompt = templates[args.templates].values()

prompt = ", ".join(list(character_prompt) + list(templates_prompt))

model_input={
    "prompt": prompt
}
try:
    output = run_replicate(model_input)
except Exception as e:
    print(f"Error: {e}")
    exit()

try:
    response=requests.get(output)
except Exception as e:
    print("Could not connect to the API. Check your internet connection.")
    exit()

filename = f"generated_image_{timestamp}.png"

with open(filename, "wb") as file:
    file.write(response.content)
print(f"Image saved to {filename}")
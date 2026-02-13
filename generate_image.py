import replicate
import requests
import time
import argparse
from helper import file_check

timestamp = int(time.time())

def run_replicate(model_input):
    output=replicate.run(
        "black-forest-labs/flux-2-pro",
        input=model_input
    )
    return output

if __name__ == "__main__":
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
        filepath = file_check(args.filepath)
        
        if filepath:
            model_input["input_image"] = open(filepath, "rb")

    try:
        output = run_replicate(model_input)
    except Exception as e:
        print(f"Error: {e}")
        exit()

    try:
        response=requests.get(output)
    except requests.exceptions.ConnectionError:
        print("Could not connect to the API. Check your internet connection.")
        exit()

    filename=f"generated_image_{timestamp}.png"



    with open(filename, "wb") as file:
        file.write(response.content)

    print(f"Image saved to {filename}")
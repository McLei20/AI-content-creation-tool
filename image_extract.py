import base64
import sys
import os
import argparse
def encode_image(filepath):
    with open(filepath, "rb") as file:
        content = file.read()
        result = base64.b64encode(content)

    return result

parser = argparse.ArgumentParser(description="Image extractor file")
parser.add_argument("filepath", help="Image filepath")

args = parser.parse_args()
if not os.path.exists(args.filepath):
    print("Image does not exist in the file path")
    sys.exit()

encode_image(args.filepath)
print(f"{args.filepath} successfully extracted")

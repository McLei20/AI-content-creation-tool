import sys
import os
import argparse
from encode_image import encode_image

parser = argparse.ArgumentParser(description="Image extractor file")
parser.add_argument("filepath", help="Image filepath")

args = parser.parse_args()
if not os.path.exists(args.filepath):
    print("Image does not exist in the file path")
    sys.exit()

encode_image(args.filepath)
print(f"{args.filepath} successfully extracted")

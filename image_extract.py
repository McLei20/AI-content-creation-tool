
import argparse
from encode_image import encode_image
from helper import file_check

parser = argparse.ArgumentParser(description="Image extractor file")
parser.add_argument("filepath", help="Image filepath")

args = parser.parse_args()
if not file_check(args.filepath):
    exit()

encode_image(args.filepath)
print(f"{args.filepath} successfully extracted")

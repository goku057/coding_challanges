import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="A script to demonstrate flags and arguments.")

parser.add_argument("-c", action="store_true", help="Number of bytes")
parser.add_argument("-l", action="store_true", help="Enable listing mode")


parser.add_argument("filename", type=str, help="The name of the file to process")


args = parser.parse_args()


# parser.add_argument("-l", "--list", action="store_true", help="Enable listing mode")




if args.c:
    file_path = args.filename
    file_size = Path(file_path).stat().st_size
    print(f"{file_size} {file_path}.")


if args.l:
    file_path = args.filename
    with open(file_path, "r") as file:
        file_lines = file.readlines()
        print(f"{len(file_lines)} {file_path}.")
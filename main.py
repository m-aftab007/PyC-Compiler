import sys
import os
import argparse

# Add the compiler module to sys.path so its internal imports work
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "modules", "compiler"))

from parser import main as parser_main

def main():
    parser = argparse.ArgumentParser(description="Compiler Construction Project")
    parser.add_argument("input_file", help="Path to the C source file to compile")
    args = parser.parse_args()

    input_path = os.path.abspath(args.input_file)
    if not os.path.isfile(input_path):
        print(f"Error: Input file '{input_path}' not found.", file=sys.stderr)
        sys.exit(1)

    print(f"Compiling: {input_path}")
    parser_main(input_path)

if __name__ == "__main__":
    main()

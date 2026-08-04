import sys
import typing


def main():
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        sys.exit(1)
    path = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{path}'")
    try:
        io: typing.IO = open(path, "r", encoding="utf-8")
        content = io.read()
        print("---")
        print(content, end="")
        print("---")
        io.close()
        print("File 'ancient_fragment.txt' closed.")

    except Exception as e:
        print(f"Error opening file '{path}': {e}")


if __name__ == "__main__":
    main()

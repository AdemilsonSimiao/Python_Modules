import sys
import typing


def main():
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        sys.exit()
    path = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{path}'")
    try:
        io: typing.IO = open(path, "r", encoding="utf-8")
        content = io.read()
        print("---")
        print(content, end="")
        print("---")
        io.close()
        print(f"File '{path}' closed.")
    except Exception as error:
        sys.stderr.write(f"[STDERR] Error opening file"
                         f"'{path}': {error}\n")
        sys.exit(1)
    print("\nTransform data:")
    print("---")
    new_content = ""
    line = ""
    for char in content:
        if char == "\n":
            new_content = new_content + line + "#\n"
            line = ""
        elif char != "\r":
            line = line + char
    if len(line) > 0:
        new_content = new_content + line + "#\n"
    if len(new_content) > 0:
        clean_content = ""
        count = 0
        limit = len(new_content) - 1
        for c in new_content:
            if count < limit:
                clean_content = clean_content + c
            count = count + 1
        new_content = clean_content
    print(new_content)
    print("---")
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    raw = sys.stdin.readline()
    save = ""
    for char in raw:
        if char != "\n" and char != "\r":
            save = save + char
    if len(save) > 0:
        print(f"Saving data to '{save}'")
        try:
            writed: typing.IO = open(save, "w", encoding="utf-8")
            writed.write(new_content)
            writed.close()
            print(f"Data saved in file '{save}'.")
        except Exception as error:
            sys.stderr.write(f"[STDERR] Error opening file"
                             f"'{save}': {error}\n")
            print("Data not saved.")
    else:
        print(f"Data saved in file '{save}'.")


if __name__ == "__main__":
    main()

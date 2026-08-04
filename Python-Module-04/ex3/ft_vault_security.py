def secure_archive(name, action="r", to_write=""):
    try:
        if action == "r":
            with open(name, "r", encoding="utf-8") as file:
                content = file.read()
                return (True, content)
        elif action == "w":
            with open(name, "w", encoding="utf-8") as file:
                file.write(to_write)
                return (True, "Content successfully written to file")
    except Exception as error:
        return (False, str(error))


def main():
    print("=== Cyber Archives Security ===")
    print("Using 'secure_archive' to read from a nonexistent file:")
    res1 = secure_archive("/not/existing/file")
    print(res1)
    print("Using 'secure_archive' to read from an inaccessible file:")
    res2 = secure_archive("/etc/master.passwd")
    print(res2)
    print("Using 'secure_archive' to read from a regular file:")
    res3 = secure_archive("ancient_fragment.txt", "r")
    print(res3)
    print("Using 'secure_archive' to write previous content to a new file:")
    if res3[0]:
        res4 = secure_archive("new_vault_file.txt", "w", res3[1])
        print(res4)


if __name__ == "__main__":
    main()

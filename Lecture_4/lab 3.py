
class DocumentReadError(Exception):
    pass


def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        raise DocumentReadError("Error: File was not found!")

    except PermissionError:
        raise DocumentReadError("Error: You do not have permission to read this file!")

    except UnicodeDecodeError:
        raise DocumentReadError("Error: File is not valid UTF-8 text!")

    else:
        print("\n===== FILE CONTENT =====")
        print(content)
        print("========================")


def main():
    print("===== ROBUST FILE READER =====")

    filename = input("Enter file name: ")

    try:
        read_file(filename)

    except DocumentReadError as error:
        print(error)


if __name__ == "__main__":
    main()

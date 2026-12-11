from image_inspector import inspect_image

def main():
    print("=" * 40)
    print("              FILEFORGE")
    print("=" * 40)

    print("Version: 0.1.0")
    print("Status: Development started")
    print("Platform: macOS")

    print("=" * 40)

    file_path = input("Введите путь к файлу: ").strip()
    if not file_path:
        print("Error: empty input")
        return

    try:
        image_info = inspect_image(file_path)
    except FileNotFoundError as error:
        print(error)
    except IsADirectoryError as error:
        print(error)
    except ValueError as error:
        print(error)
    else:
        for key, value in image_info.items():
            print(f"{key}: {value}")



if __name__ == "__main__":
    main()

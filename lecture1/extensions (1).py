EXTENSION_TYPES = {
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "gif": "image/gif",
    "png": "image/png",
    "pdf": "application/pdf",
    "zip": "application/zip",
    "txt": "text/plain"
}


def main():
    name = input("File Name: ").lower().strip()
    print(finding_type(name))


def finding_type(file_name):
    extension = file_name.split(".")[-1]
    unknown_ext = "application/octet-stream"
    if "." in file_name:
        return EXTENSION_TYPES.get(extension, unknown_ext)
    else:
        return unknown_ext


if __name__ == "__main__":
    main()

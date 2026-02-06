import os

def scan_directory(root_path):
    files_data = []

    for root, _, files in os.walk(root_path):
        for file in files:
            full_path = os.path.join(root, file)
            try:
                stat = os.stat(full_path)
                files_data.append({
                    "name": file,
                    "path": full_path,
                    "size": stat.st_size,
                    "modified": stat.st_mtime,
                    "extension": os.path.splitext(file)[1].lower()
                })
            except Exception:
                pass

    return files_data


# ✅ Test block (runs only when executed directly)
if __name__ == "__main__":
    data = scan_directory(".")
    print(f"✅ Files scanned: {len(data)}")
    for f in data[:5]:
        print(f)

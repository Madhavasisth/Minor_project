import hashlib
import os
import time

HASH_FILE = "hashes.txt"

def get_hash(file_path):
    h = hashlib.sha256()
    try:
        with open(file_path, 'rb') as file:
            while chunk := file.read(4096):
                h.update(chunk)
        return h.hexdigest()
    except:
        return None

def store_hash(file_path):
    file_hash = get_hash(file_path)
    
    if file_hash:
        with open(HASH_FILE, "a") as f:
            f.write(f"{file_path}|{file_hash}\n")
        print("✅ Hash stored")
    else:
        print("❌ File error")

def verify_file(file_path):
    current_hash = get_hash(file_path)

    if not os.path.exists(HASH_FILE):
        print("No hash database found")
        return

    with open(HASH_FILE, "r") as f:
        for line in f:
            stored_file, stored_hash = line.strip().split("|")

            if stored_file == file_path:
                if stored_hash == current_hash:
                    print("✅ File is SAFE")
                else:
                    print("❌ File MODIFIED")
                return

    print("⚠️ File not found in records")

def monitor_directory(folder):
    print(f"Monitoring {folder}... Press CTRL+C to stop")
    
    previous_hashes = {}

    while True:
        for filename in os.listdir(folder):
            path = os.path.join(folder, filename)

            if os.path.isfile(path):
                new_hash = get_hash(path)

                if path not in previous_hashes:
                    previous_hashes[path] = new_hash

                elif previous_hashes[path] != new_hash:
                    print(f"⚠️ Change detected in {filename}")
                    previous_hashes[path] = new_hash

        time.sleep(5)

while True:
    print("\n1. Store File Hash")
    print("2. Verify File")
    print("3. Monitor Folder")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        path = input("Enter file path: ")
        store_hash(path)

    elif choice == "2":
        path = input("Enter file path: ")
        verify_file(path)

    elif choice == "3":
        folder = input("Enter folder path: ")
        monitor_directory(folder)

    elif choice == "4":
        break

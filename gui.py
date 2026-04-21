import hashlib
import os
import tkinter as tk
from tkinter import filedialog, messagebox

HASH_FILE = "hashes.txt"

# Generate hash
def get_hash(file_path):
    h = hashlib.sha256()
    try:
        with open(file_path, 'rb') as file:
            while chunk := file.read(4096):
                h.update(chunk)
        return h.hexdigest()
    except:
        return None

# Store hash
def store_hash():
    file_path = filedialog.askopenfilename()
    if not file_path:
        return
    
    file_hash = get_hash(file_path)
    
    if file_hash:
        with open(HASH_FILE, "a") as f:
            f.write(f"{file_path}|{file_hash}\n")
        messagebox.showinfo("Success", "Hash Stored Successfully!")
    else:
        messagebox.showerror("Error", "File Error")

# Verify hash
def verify_file():
    file_path = filedialog.askopenfilename()
    if not file_path:
        return

    current_hash = get_hash(file_path)

    if not os.path.exists(HASH_FILE):
        messagebox.showwarning("Warning", "No hash database found")
        return

    with open(HASH_FILE, "r") as f:
        for line in f:
            stored_file, stored_hash = line.strip().split("|")

            if stored_file == file_path:
                if stored_hash == current_hash:
                    messagebox.showinfo("Result", "✅ File is SAFE")
                else:
                    messagebox.showerror("Result", "❌ File MODIFIED")
                return

    messagebox.showwarning("Result", "File not found in records")

# GUI window
root = tk.Tk()
root.title("File Integrity Checker")
root.geometry("400x250")

# Title
label = tk.Label(root, text="File Integrity Checker", font=("Arial", 16))
label.pack(pady=20)

# Buttons
btn1 = tk.Button(root, text="Store File Hash", command=store_hash, width=25)
btn1.pack(pady=10)

btn2 = tk.Button(root, text="Verify File", command=verify_file, width=25)
btn2.pack(pady=10)

btn3 = tk.Button(root, text="Exit", command=root.quit, width=25)
btn3.pack(pady=10)

root.mainloop()

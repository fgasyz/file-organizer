import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# Mapping tipe file ke kategori
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".java", ".c", ".php"]
}

# Fungsi utama pengatur file
def organize_files(folder_path, output_box):
    folder = Path(folder_path)

    if not folder.exists():
        messagebox.showerror("Error", "Folder tidak ditemukan!")
        return

    moved_count = 0
    output_box.delete(1.0, tk.END)

    for file in folder.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            moved = False

            for folder_name, extensions in FILE_TYPES.items():
                if ext in extensions:
                    target_folder = folder / folder_name
                    target_folder.mkdir(exist_ok=True)
                    shutil.move(str(file), target_folder / file.name)
                    output_box.insert(tk.END, f"✅ {file.name} → {folder_name}/\n")
                    moved = True
                    moved_count += 1
                    break

            if not moved:
                other_folder = folder / "Others"
                other_folder.mkdir(exist_ok=True)
                shutil.move(str(file), other_folder / file.name)
                output_box.insert(tk.END, f"📦 {file.name} → Others/\n")
                moved_count += 1

    messagebox.showinfo("Selesai", f"🎉 {moved_count} file berhasil diatur!")

# Fungsi untuk pilih folder
def choose_folder(entry_box):
    folder = filedialog.askdirectory(title="Pilih Folder untuk Diatur")
    if folder:
        entry_box.delete(0, tk.END)
        entry_box.insert(0, folder)

# ==== GUI ====
window = tk.Tk()
window.title("File Organizer by Python 🐍")
window.geometry("600x400")
window.resizable(False, False)

# Label dan input folder
tk.Label(window, text="Pilih Folder:", font=("Segoe UI", 10, "bold")).pack(pady=5)
folder_entry = tk.Entry(window, width=50)
folder_entry.pack(pady=5)

# Tombol pilih folder
tk.Button(window, text="Browse", command=lambda: choose_folder(folder_entry), bg="#0078D7", fg="white", width=10).pack()

# Tombol mulai
tk.Button(window, text="Atur Sekarang", command=lambda: organize_files(folder_entry.get(), output_box),
           bg="#28A745", fg="white", width=15).pack(pady=10)

# Kotak output hasil
output_box = scrolledtext.ScrolledText(window, width=70, height=12, wrap=tk.WORD)
output_box.pack(pady=5)

# Jalankan GUI
window.mainloop()

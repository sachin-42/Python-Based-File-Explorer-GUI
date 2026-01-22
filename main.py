import tkinter as tk
from tkinter import ttk
files = [
    {"name": "Report", "size": 120, "type": "PDF", "date": "2024-10-10"},
    {"name": "Image", "size": 450, "type": "PNG", "date": "2024-09-01"},
    {"name": "Notes", "size": 80, "type": "TXT", "date": "2024-11-05"},
    {"name": "Video", "size": 1024, "type": "MP4", "date": "2024-08-21"},
    {"name": "Code", "size": 200, "type": "CPP", "date": "2024-12-01"}
]

root = tk.Tk()
root.title("File Explorer")
root.geometry("600x400")

columns = ("Name", "Size (KB)", "Type", "Created On")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=130)

tree.pack(fill=tk.BOTH, expand=True)


def display_files(file_list):
    tree.delete(*tree.get_children())
    for file in file_list:
        tree.insert("", tk.END, values=(
            file["name"],
            file["size"],
            file["type"],
            file["date"]
        ))


def sort_by_name():
    sorted_files = sorted(files, key=lambda x: x["name"])
    display_files(sorted_files)


def sort_by_size():
    sorted_files = sorted(files, key=lambda x: x["size"])
    display_files(sorted_files)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

btn_name = tk.Button(button_frame, text="Sort by Name", command=sort_by_name)
btn_name.pack(side=tk.LEFT, padx=10)

btn_size = tk.Button(button_frame, text="Sort by Size", command=sort_by_size)
btn_size.pack(side=tk.LEFT, padx=10)


sort_by_name()

root.mainloop()
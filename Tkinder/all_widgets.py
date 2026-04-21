import tkinter as tk
from tkinter import messagebox, filedialog

root = tk.Tk()
root.title("Smart Notes App")
root.geometry("700x500")

# ================= MENU =================

def new_file():
    text_area.delete("1.0", tk.END)

def open_file():
    file = filedialog.askopenfilename()
    if file:
        with open(file, "r") as f:
            text_area.delete("1.0", tk.END)
            text_area.insert(tk.END, f.read())

def save_file():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open(file, "w") as f:
            f.write(text_area.get("1.0", tk.END))
        messagebox.showinfo("Saved", "File Saved Successfully")

menu = tk.Menu(root)
file_menu = tk.Menu(menu, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
menu.add_cascade(label="File", menu=file_menu)

root.config(menu=menu)

# ================= TOP FRAME =================

top_frame = tk.Frame(root, bg="lightblue", height=60)
top_frame.pack(fill="x")

tk.Label(top_frame, text="Title").grid(row=0, column=0, padx=10, pady=10)

title_var = tk.StringVar()
title_entry = tk.Entry(top_frame, textvariable=title_var, width=40)
title_entry.grid(row=0, column=1)

def show_title():
    messagebox.showinfo("Title", title_var.get())

tk.Button(top_frame, text="Show Title", command=show_title).grid(row=0, column=2, padx=10)

# ================= CENTER FRAME =================

center_frame = tk.Frame(root)
center_frame.pack(fill="both", expand=True)

scroll = tk.Scrollbar(center_frame)
scroll.pack(side="right", fill="y")

text_area = tk.Text(center_frame, yscrollcommand=scroll.set)
text_area.pack(fill="both", expand=True)

scroll.config(command=text_area.yview)

# ================= BOTTOM FRAME =================

bottom = tk.Frame(root, bg="lightgray", height=50)
bottom.pack(fill="x")

def clear_text():
    if messagebox.askyesno("Confirm", "Clear Notes?"):
        text_area.delete("1.0", tk.END)

tk.Button(bottom, text="Clear", command=clear_text).pack(side="left", padx=20, pady=10)

def word_count():
    words = len(text_area.get("1.0", tk.END).split())
    messagebox.showinfo("Words", f"Word Count = {words}")

tk.Button(bottom, text="Word Count", command=word_count).pack(side="left")

root.mainloop()
import tkinter as tk

root = tk.Tk()
root.title("My App")  # window title
root.geometry("400x300")
tk.Label(root, text="Username").grid(row=0, column=0)
user = tk.Entry(root)
user.grid(row=0, column=1)
tk.Label(root, text="Password").grid(row=0, column=2)
password = tk.Entry(root)
password.grid(row=0, column=3)
tk.Button(root, text="Login").grid(row=4, column=2)

root.mainloop()
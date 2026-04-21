import tkinter as tk

root = tk.Tk()        # create window
root.title("My App")  # window title
root.geometry("400x300")
label = tk.Label(root, text="Hello Sabari")
label.pack()

button = tk.Button(root, text="Click Me")
button.pack()

entry = tk.Entry(root)
entry.pack()

def show():
    print(entry.get())
    entry.delete(0, tk.END)

btn = tk.Button(root, text="Print", command=show)
btn.pack()


root.mainloop()       # run app


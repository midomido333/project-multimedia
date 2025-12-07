import tkinter as tk

root = tk.Tk()
root.geometry("300x150")
root.title("Login Form")
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=2)

tk.Label(root, text="Username").grid(
    row=0, column=0, sticky="e", padx=10, pady=5)
username = tk.Entry(root)
username.grid(row=0, column=1, sticky="we", padx=10, pady=5)

tk.Label(root, text="Password").grid(
    row=1, column=0, sticky="e", padx=10, pady=5)
password = tk.Entry(root, show="*")
password.grid(row=1, column=1, sticky="we", padx=10, pady=5)

btn = tk.Button(root, text="Login")
btn.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()

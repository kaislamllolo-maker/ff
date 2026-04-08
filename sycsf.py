from tkinter import *
def check_password():
    entered = entry.get()
    if entered == "admin123":
        result.config(text="Access Granted")
    else:
        result.config(text="Access Denied")
root = Tk()
root.title("Password App")
root.geometry("300x200")
Label(root, text="Enter Password:").pack(pady=10)
entry = Entry(root, show="*")
entry.pack(pady=5)
Button(root, text="Submit", command=check_password).pack(pady=10)
result = Label(root, text="")
result.pack(pady=5)
root.mainloop()
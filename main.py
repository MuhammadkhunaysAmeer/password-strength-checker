import tkinter as tk

def check_password_strength():
    password = entry_password.get()

    if len(password) < 6:
        label_result.config(text="Weak Password", fg="red")
    elif len(password) >= 6 and any(char.isdigit() for char in password) and any(not char.isalnum() for char in password):
        label_result.config(text="Strong Password", fg="green")
    else:
        label_result.config(text="Medium Password", fg="orange")

root = tk.Tk()
root.title("Password Strength Checker")

root.geometry("350x200")


label_instruction = tk.Label(root, text="Enter your password:", font=("Arial", 12))
label_instruction.pack(pady=10)

entry_password = tk.Entry(root, show="*", font=("Arial", 12))
entry_password.pack(pady=10)

button_check = tk.Button(root, text="Check Strength", font=("Arial", 12), command=check_password_strength)
button_check.pack(pady=10)

label_result = tk.Label(root, text="Password Strength: ", font=("Arial", 12))
label_result.pack(pady=10)


root.mainloop()

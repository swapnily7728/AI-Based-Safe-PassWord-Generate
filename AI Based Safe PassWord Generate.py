import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password():
    try:
        # Get password length from the slider
        length = length_slider.get()
        include_letters = letters_var.get()
        include_numbers = numbers_var.get()
        include_special = special_var.get()

        # Ensure at least one character type is selected
        if not (include_letters or include_numbers or include_special):
            messagebox.showwarning("Input Error", "Please select at least one character type!")
            return

        # Build the character pool based on user preferences
        char_pool = ""
        if include_letters:
            char_pool += string.ascii_letters  # a-z, A-Z
        if include_numbers:
            char_pool += string.digits  # 0-9
        if include_special:
            char_pool += string.punctuation  # Special characters

        # Generate the password
        password = ''.join(random.choice(char_pool) for _ in range(length))

        # Display the generated password
        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# Create the main Tkinter window
root = tk.Tk()
root.title("AI-Based Password Generator")
root.geometry("400x300")
root.resizable(False, False)

# Title Label
title_label = tk.Label(root, text="AI-Based Password Generator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Password Length Selection
length_frame = tk.Frame(root)
length_frame.pack(pady=5)
length_label = tk.Label(length_frame, text="Password Length:")
length_label.pack(side=tk.LEFT)
length_slider = tk.Scale(length_frame, from_=8, to=32, orient=tk.HORIZONTAL)
length_slider.set(12)
length_slider.pack(side=tk.RIGHT)

# Options for Password Content
options_frame = tk.Frame(root)
options_frame.pack(pady=10)
letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
special_var = tk.BooleanVar(value=True)
letters_check = tk.Checkbutton(options_frame, text="Include Letters", variable=letters_var)
numbers_check = tk.Checkbutton(options_frame, text="Include Numbers", variable=numbers_var)
special_check = tk.Checkbutton(options_frame, text="Include Special Characters", variable=special_var)
letters_check.grid(row=0, column=0, padx=10, pady=5)
numbers_check.grid(row=0, column=1, padx=10, pady=5)
special_check.grid(row=0, column=2, padx=10, pady=5)

# Password Display
password_frame = tk.Frame(root)
password_frame.pack(pady=10)
password_label = tk.Label(password_frame, text="Generated Password:")
password_label.pack(side=tk.LEFT)
password_entry = tk.Entry(password_frame, font=("Arial", 12), width=30)
password_entry.pack(side=tk.RIGHT)

# Generate Button
generate_button = tk.Button(root, text="Generate Password", font=("Arial", 12), command=generate_password)
generate_button.pack(pady=10)

# Run the Tkinter event loop
root.mainloop()

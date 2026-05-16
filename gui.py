import os
import tkinter as tk
from tkinter import messagebox
from translator import load_translations, translate_text

# Locate the dataset correctly
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "translations.json")

class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Machine Translation")
        self.root.geometry("500x400")
        self.root.configure(bg="#f4f6f9")

        # Load translation dataset
        self.dictionary = load_translations(DATA_FILE)

        # Build GUI Components
        
        # 1. Application Title
        title_label = tk.Label(root, text="English to Hindi Translator", font=("Segoe UI", 18, "bold"), bg="#f4f6f9", fg="#2a2a2a")
        title_label.pack(pady=25)

        # 2. Input Setup Grouping
        input_frame = tk.Frame(root, bg="#f4f6f9")
        input_frame.pack(pady=10)

        input_prompt = tk.Label(input_frame, text="Enter English Text:", font=("Segoe UI", 12), bg="#f4f6f9")
        input_prompt.grid(row=0, column=0, padx=10, pady=5)
        
        self.text_input = tk.Entry(input_frame, width=32, font=("Segoe UI", 12))
        self.text_input.grid(row=0, column=1, padx=5, pady=5)
        
        # Allow hitting "Enter" key to run translate
        self.text_input.bind('<Return>', lambda event: self.translate())

        # 3. Translate Action Button
        btn = tk.Button(root, text="Translate Text", command=self.translate, font=("Segoe UI", 12, "bold"), bg="#0066cc", fg="white", cursor="hand2", padx=20, pady=5, borderwidth=0)
        btn.pack(pady=20)

        # 4. Result text view
        self.output_label = tk.Label(root, text="Translated Text will appear here", font=("Segoe UI", 14), bg="#f4f6f9", fg="#7a7a7a", wraplength=450)
        self.output_label.pack(pady=20)
        
        if not self.dictionary:
            messagebox.showerror("Error", "Could not load translations.json dataset. Ensure the file sits in the same directory.")

    def translate(self):
        user_text = self.text_input.get()
        if not user_text.strip():
            messagebox.showwarning("Warning", "Please provide English text to translate.")
            return

        # Perform logic abstraction translation!
        translated = translate_text(user_text, self.dictionary)
        
        # Render update into GUI
        self.output_label.config(text=f"Translated Text:\n\n{translated}", fg="#1a1a1a", font=("Segoe UI", 15, "bold"))


if __name__ == "__main__":
    # Create the root window and pass it into the Tkinter App class
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()

import tkinter as tk
from tkinter import messagebox, ttk
import random
import string

class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔒 Password Strength Checker & Generator")
        self.root.geometry("500x550")
        self.root.resizable(False, False)
        
        # Title
        title = tk.Label(root, text="🔒 Password Tool", font=("Arial", 20, "bold"), 
                        bg="#4a6fa5", fg="white", pady=15)
        title.pack(fill=tk.X)
        
        # Frame
        frame = tk.Frame(root, bg="white", padx=20, pady=20)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Check Password Section
        tk.Label(frame, text="Check Password Strength:", font=("Arial", 14, "bold"), 
                bg="white").pack(anchor=tk.W, pady=(0, 10))
        
        self.password_entry = tk.Entry(frame, show="*", font=("Arial", 14), width=30)
        self.password_entry.pack(fill=tk.X, pady=(0, 10))
        
        check_btn = tk.Button(frame, text="Check Strength", command=self.check_password,
                             bg="#4a6fa5", fg="white", font=("Arial", 12, "bold"),
                             padx=10, pady=8)
        check_btn.pack(fill=tk.X, pady=(0, 15))
        
        self.result_label = tk.Label(frame, text="", font=("Arial", 12), bg="white", 
                                    wraplength=400, justify=tk.LEFT)
        self.result_label.pack(anchor=tk.W, pady=(0, 10))
        
        self.strength_bar = ttk.Progressbar(frame, length=400, mode='determinate')
        self.strength_bar.pack(fill=tk.X, pady=(0, 10))
        
        # Generate Password Section
        tk.Label(frame, text="Generate Strong Password:", font=("Arial", 14, "bold"), 
                bg="white").pack(anchor=tk.W, pady=(15, 10))
        
        length_frame = tk.Frame(frame, bg="white")
        length_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(length_frame, text="Length:", font=("Arial", 12), bg="white").pack(side=tk.LEFT)
        
        self.length_var = tk.IntVar(value=16)
        length_spin = tk.Spinbox(length_frame, from_=8, to=32, textvariable=self.length_var,
                                font=("Arial", 12), width=5)
        length_spin.pack(side=tk.LEFT, padx=10)
        
        gen_btn = tk.Button(frame, text="Generate Password", command=self.generate_password,
                           bg="#28a745", fg="white", font=("Arial", 12, "bold"),
                           padx=10, pady=8)
        gen_btn.pack(fill=tk.X, pady=(0, 10))
        
        self.generated_password = tk.Entry(frame, font=("Arial", 14), width=30, state="readonly")
        self.generated_password.pack(fill=tk.X, pady=(0, 10))
        
        copy_btn = tk.Button(frame, text="Copy to Clipboard", command=self.copy_password,
                            bg="#17a2b8", fg="white", font=("Arial", 11),
                            padx=10, pady=5)
        copy_btn.pack(fill=tk.X)
    
    def check_password(self):
        password = self.password_entry.get()
        
        if not password:
            messagebox.showwarning("Warning", "Please enter a password!")
            return
        
        score = 0
        feedback = []
        
        # Length check
        if len(password) >= 8:
            score += 2
            feedback.append("✓ Good length (8+ characters)")
        else:
            feedback.append("✗ Too short (use 8+ characters)")
        
        # Uppercase check
        if any(c.isupper() for c in password):
            score += 1
            feedback.append("✓ Contains uppercase")
        else:
            feedback.append("✗ Add uppercase letters")
        
        # Lowercase check
        if any(c.islower() for c in password):
            score += 1
            feedback.append("✓ Contains lowercase")
        else:
            feedback.append("✗ Add lowercase letters")
        
        # Number check
        if any(c.isdigit() for c in password):
            score += 1
            feedback.append("✓ Contains numbers")
        else:
            feedback.append("✗ Add numbers")
        
        # Special character check
        special_chars = string.punctuation
        if any(c in special_chars for c in password):
            score += 1
            feedback.append("✓ Contains special characters")
        else:
            feedback.append("✗ Add special characters (!@#$%^&*)")
        
        # Calculate strength
        max_score = 6
        percentage = (score / max_score) * 100
        
        if percentage >= 80:
            strength = "🟢 VERY STRONG"
            color = "#28a745"
        elif percentage >= 60:
            strength = "🟡 STRONG"
            color = "#ffc107"
        elif percentage >= 40:
            strength = "🟠 MODERATE"
            color = "#fd7e14"
        else:
            strength = "🔴 WEAK"
            color = "#dc3545"
        
        # Display results
        self.result_label.config(text=f"Strength: {strength}\n\n" + "\n".join(feedback), fg=color)
        self.strength_bar['value'] = percentage
    
    def generate_password(self):
        length = self.length_var.get()
        
        # Ensure all character types
        password = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(string.punctuation)
        ]
        
        # Fill rest randomly
        all_chars = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation
        password += random.choices(all_chars, k=length-4)
        
        # Shuffle
        random.shuffle(password)
        password = ''.join(password)
        
        self.generated_password.config(value=password)
    
    def copy_password(self):
        password = self.generated_password.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied!", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "Generate a password first!")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()

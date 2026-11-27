import os
import tkinter as tk
from tkinter import filedialog, messagebox

def analyze_structure(folder_path, output_file="structure_analysis.txt"):
    with open(output_file, "w", encoding="utf-8") as out:
        for root, dirs, files in os.walk(folder_path):
            # Folder level indentation
            level = root.replace(folder_path, '').count(os.sep)
            indent = ' ' * 4 * level
            out.write(f"{indent}📂 {os.path.basename(root) or folder_path}\n")

            for file in files:
                file_path = os.path.join(root, file)
                sub_indent = ' ' * 4 * (level + 1)
                out.write(f"{sub_indent}📜 {file}\n")
                out.write(f"{sub_indent}{'-'*60}\n")

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                        for line in content.splitlines():
                            out.write(f"{sub_indent}{line}\n")
                except Exception as e:
                    out.write(f"{sub_indent}[Error reading file: {e}]\n")

                out.write("\n")

    return output_file

# GUI Function
def open_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        try:
            result_file = analyze_structure(folder_selected)
            messagebox.showinfo("✅ Done", f"Structure saved in:\n{result_file}")
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")

# Main GUI
root = tk.Tk()
root.title("Structure Analyzer")
root.geometry("400x200")
root.resizable(False, False)
root.config(bg="#1c1c1c")

label = tk.Label(root, text="📁 Structure Analyzer", font=("Arial", 16, "bold"), fg="white", bg="#1c1c1c")
label.pack(pady=20)

button = tk.Button(root, text="Select Folder to Analyze", command=open_folder, font=("Arial", 12, "bold"),
                   bg="#4CAF50", fg="white", relief="raised", padx=10, pady=5)
button.pack(pady=30)

root.mainloop()

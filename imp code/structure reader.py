import os
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import re
import threading

class StructureGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Beautiful Structure Generator")
        self.root.geometry("900x750")
        self.root.configure(bg="#f5f5f5")
        
        # Set style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="Beautiful Structure Generator", 
            font=("Helvetica", 18, "bold"),
            foreground="#2c3e50"
        )
        title_label.pack(pady=10)
        
        # Directory selection frame
        dir_frame = ttk.Frame(main_frame)
        dir_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(
            dir_frame,
            text="Select where to create the structure:",
            font=("Helvetica", 10)
        ).pack(anchor=tk.W)
        
        # Directory path and browse button
        path_frame = ttk.Frame(dir_frame)
        path_frame.pack(fill=tk.X, pady=5)
        
        self.dir_path = tk.StringVar()
        path_entry = ttk.Entry(
            path_frame, 
            textvariable=self.dir_path,
            font=("Helvetica", 10)
        )
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        browse_btn = ttk.Button(
            path_frame,
            text="Browse",
            command=self.browse_directory
        )
        browse_btn.pack(side=tk.RIGHT)
        
        # Description
        desc_label = ttk.Label(
            main_frame,
            text="Paste your folder structure in tree format. Example:\n"
                 "project/\n"
                 "├── src/\n"
                 "│   ├── main.py\n"
                 "│   └── utils.py\n"
                 "└── README.md",
            justify=tk.LEFT,
            foreground="#34495e"
        )
        desc_label.pack(pady=10)
        
        # Input text area
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.input_text = scrolledtext.ScrolledText(
            input_frame, 
            width=80, 
            height=20,
            font=("Consolas", 10),
            wrap=tk.WORD
        )
        self.input_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=10)
        
        # Generate button
        self.generate_btn = ttk.Button(
            button_frame,
            text="Generate Structure",
            command=self.start_generation,
            style="Accent.TButton"
        )
        self.generate_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_btn = ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_input
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_label = ttk.Label(
            main_frame,
            text="Ready to generate structure",
            foreground="#7f8c8d"
        )
        self.status_label.pack(pady=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(
            main_frame,
            mode='indeterminate'
        )
        self.progress.pack(fill=tk.X, pady=5)
     
        # Configure styles
        self.style.configure("Accent.TButton", background="#3498db", foreground="white")
        self.style.map("Accent.TButton", background=[("active", "#2980b9")])
        
        # Add sample structure for testing
        sample_structure = """pprly/
├── server/
│   ├── src/
│   │   ├── routes/
│   │   │   ├── auth.ts
│   │   │   ├── dashboard.ts
│   │   │   ├── profile.ts
│   │   │   └── upload.ts
│   │   ├── services/
│   │   │   ├── ai-service.ts
│   │   │   └── firebase-admin.ts
│   │   └── server.ts
│   ├── package.json
│   └── tsconfig.json
├── shared/
│   ├── src/
│   │   ├── schema.ts
│   │   ├── types.ts
│   │   └── index.ts
│   └── package.json
├── .env.example
├── firebase.json
├── package.json
└── tsconfig.json"""
        
        self.input_text.insert(tk.END, sample_structure)
        
    def browse_directory(self):
        """Open a dialog to select directory"""
        directory = filedialog.askdirectory(title="Select where to create the structure")
        if directory:
            self.dir_path.set(directory)
        
    def clear_input(self):
        self.input_text.delete(1.0, tk.END)
        
    def start_generation(self):
        # Get the structure definition from the text area
        structure_text = self.input_text.get(1.0, tk.END).strip()
        
        if not structure_text:
            messagebox.showerror("Error", "Please enter a structure definition")
            return
            
        # Get the directory path
        base_dir = self.dir_path.get().strip()
        if not base_dir:
            messagebox.showerror("Error", "Please select a directory to create the structure")
            return
            
        # Create directory if it doesn't exist
        if not os.path.exists(base_dir):
            try:
                os.makedirs(base_dir)
            except Exception as e:
                messagebox.showerror("Error", f"Could not create directory: {str(e)}")
                return
            
        # Start generation in a separate thread to keep UI responsive
        self.generate_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Generating structure...")
        self.progress.start()
        
        # Use a wrapper function to handle exceptions properly
        def generate_wrapper():
            try:
                success = self.parse_and_create_structure(structure_text, base_dir)
                if success:
                    self.root.after(0, lambda: self.status_label.config(
                        text=f"Structure created successfully at {base_dir}"
                    ))
                    self.root.after(0, lambda: messagebox.showinfo(
                        "Success", 
                        f"Structure created successfully at {base_dir}"
                    ))
                else:
                    self.root.after(0, lambda: self.status_label.config(
                        text="Failed to create structure"
                    ))
                    self.root.after(0, lambda: messagebox.showerror(
                        "Error", 
                        "Failed to create structure. Check the format of your input."
                    ))
            except Exception as e:
                error_msg = str(e)  # Capture the error message in a local variable
                self.root.after(0, lambda: self.status_label.config(
                    text=f"Error: {error_msg}"
                ))
                self.root.after(0, lambda: messagebox.showerror(
                    "Error", 
                    f"Failed to create structure: {error_msg}"
                ))
            finally:
                self.root.after(0, lambda: self.progress.stop())
                self.root.after(0, lambda: self.generate_btn.config(state=tk.NORMAL))
        
        thread = threading.Thread(target=generate_wrapper)
        thread.daemon = True
        thread.start()
    
    def parse_and_create_structure(self, structure_text, base_dir):
        """Parse the tree structure and create folders and files"""
        lines = structure_text.split('\n')
        
        # First, find the root directory name
        root_line = lines[0].strip()
        if root_line.endswith('/'):
            root_line = root_line[:-1]
        
        # Create the root directory
        root_path = os.path.join(base_dir, root_line)
        os.makedirs(root_path, exist_ok=True)
        
        # Stack to keep track of current directory path and level
        stack = [(root_path, -1)]  # (path, level)
        
        for i in range(1, len(lines)):
            line = lines[i].rstrip()
            if not line:
                continue
                
            # Calculate the indentation level
            # Count the number of tree characters at the beginning
            level = 0
            for char in line:
                if char in ['├', '│', '└', ' ']:
                    level += 1
                elif char == '─':
                    continue
                else:
                    break
            
            # Extract the item name
            item_name = re.sub(r'^[├│└──\s]+', '', line).strip()
            
            # Handle parentheses content like (static assets)
            if '(' in item_name and ')' in item_name:
                # This is a directory with description, remove the description
                item_name = re.sub(r'\s*\([^)]*\)', '', item_name).strip()
            
            # Determine if it's a directory or file
            is_directory = (item_name.endswith('/') or 
                           not '.' in os.path.basename(item_name) or
                           item_name == '' or
                           line.endswith('/'))
            
            # If it's empty after removing parentheses, skip
            if not item_name:
                continue
                
            # Remove trailing slash if present
            if item_name.endswith('/'):
                item_name = item_name[:-1]
                is_directory = True
            
            # Pop from stack until we find the parent at the correct level
            while stack and stack[-1][1] >= level:
                stack.pop()
            
            if not stack:
                # Should not happen if the structure is valid
                continue
                
            # Get the parent directory
            parent_path, _ = stack[-1]
            full_path = os.path.join(parent_path, item_name)
            
            if is_directory:
                # Create directory
                os.makedirs(full_path, exist_ok=True)
                # Push to stack for children
                stack.append((full_path, level))
            else:
                # Create file
                parent_dir = os.path.dirname(full_path)
                if not os.path.exists(parent_dir):
                    os.makedirs(parent_dir, exist_ok=True)
                
                # Create the file with appropriate content
                with open(full_path, 'w') as f:
                    if item_name == 'package.json':
                        f.write('{\n  "name": "project",\n  "version": "1.0.0"\n}')
                    elif item_name.endswith('.ts') or item_name.endswith('.tsx'):
                        f.write(f"// {item_name}\n\nexport default function Example() {{\n  return <div>Example</div>\n}}")
                    elif item_name.endswith('.py'):
                        f.write(f"# {item_name}\n\ndef main():\n    pass\n\nif __name__ == \"__main__\":\n    main()")
                    elif item_name.endswith('.css'):
                        f.write(f"/* {item_name} */\n\nbody {{\n  margin: 0;\n  padding: 0;\n}}")
                    elif item_name.startswith('.env'):
                        f.write(f"# {item_name}\n\n# Add your environment variables here")
                    elif item_name.endswith('.json'):
                        f.write('{\n  "key": "value"\n}')
                    elif item_name.endswith('.html'):
                        f.write(f"<!DOCTYPE html>\n<html>\n<head>\n  <title>{item_name}</title>\n</head>\n<body>\n  <h1>{item_name}</h1>\n</body>\n</html>")
                    else:
                        f.write(f"# {item_name}\n")
        
        return True

def main():
    root = tk.Tk()
    app = StructureGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
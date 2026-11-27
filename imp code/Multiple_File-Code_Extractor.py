#!/usr/bin/env python3
"""
Universal Code Extractor – professional GUI application
Extracts all files from a directory tree into a single structured text file.
Author: Expert Python Developer
"""

import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import threading

# ----------------------------------------------------------------------
# Core extraction logic
# ----------------------------------------------------------------------

def is_text_file(filepath: Path) -> bool:
    """
    Heuristic to detect whether a file is text or binary.
    Reads the first few bytes and checks for null bytes or high control chars.
    """
    try:
        with open(filepath, 'rb') as f:
            chunk = f.read(1024)
            if b'\x00' in chunk:
                return False
            # If more than 30% of chars are non-printable (and not common whitespace), consider binary
            text_chars = bytearray({7,8,9,10,12,13,27} | set(range(0x20, 0x7f)) | set(range(0x80, 0x100)))
            if len(chunk) == 0:
                return True  # empty file treated as text
            non_text = [byte for byte in chunk if byte not in text_chars]
            if len(non_text) / len(chunk) > 0.30:
                return False
        return True
    except Exception:
        return False

def extract_tree(source_dir: str, output_file: str, skip_binary: bool = True,
                 progress_callback=None, warn_callback=None):
    """
    Walk a directory tree, read every file, and concatenate them into a single text file.
    Output format:
        ==============================
        FILE: relative/path/to/file
        ==============================
        <file content>
        (blank line between files)

    Parameters:
        source_dir      – root directory to scan.
        output_file     – full path to the .txt output file.
        skip_binary     – if True, binary files are marked as skipped.
        progress_callback – callable(current, total) to update progress bar.
        warn_callback   – callable(message) for warning logs.
    """
    source = Path(source_dir).resolve()
    out = Path(output_file).resolve()

    # Collect all files (not directories)
    all_files = [p for p in source.rglob('*') if p.is_file()]
    total = len(all_files)
    skipped_count = 0
    error_files = []

    with out.open('w', encoding='utf-8', errors='replace') as fout:
        for idx, filepath in enumerate(all_files, 1):
            relative = filepath.relative_to(source)
            header = f"==============================\nFILE: {relative}\n==============================\n"
            fout.write(header)

            # Check if we should read the content
            if skip_binary and not is_text_file(filepath):
                fout.write("[Binary file – content skipped]\n\n")
                skipped_count += 1
                if warn_callback:
                    warn_callback(f"Skipped binary: {relative}")
            else:
                try:
                    # Read as text, replacing undecodable bytes
                    content = filepath.read_text(encoding='utf-8', errors='replace')
                    fout.write(content)
                    if not content.endswith('\n'):
                        fout.write('\n')
                    fout.write('\n')  # blank line separator
                except Exception as e:
                    fout.write(f"[Error reading file: {e}]\n\n")
                    error_files.append(str(relative))
                    if warn_callback:
                        warn_callback(f"Error reading {relative}: {e}")

            if progress_callback:
                progress_callback(idx, total)

    # Summary
    return {
        'total': total,
        'skipped_skipped': skipped_count,
        'errors': error_files
    }

# ----------------------------------------------------------------------
# GUI Application
# ----------------------------------------------------------------------

class UniversalExtractorApp:
    def __init__(self, root):
        self.root = root
        root.title("Universal Code Extractor")
        root.geometry("650x500")
        root.minsize(600, 450)
        # Center on screen
        self.center_window()

        # Style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()

        # Variables
        self.source_path = tk.StringVar()
        self.output_dir = tk.StringVar()
        self.output_filename = tk.StringVar(value="extracted_code.txt")
        self.skip_binary = tk.BooleanVar(value=True)
        self.extraction_running = False

        # Build UI
        self.create_widgets()

        # Handle window close
        root.protocol("WM_DELETE_WINDOW", self.on_close)

    def configure_styles(self):
        self.style.configure('Title.TLabel', font=('Segoe UI', 12, 'bold'))
        self.style.configure('Heading.TLabel', font=('Segoe UI', 10, 'bold'))
        self.style.configure('Status.TLabel', font=('Segoe UI', 9), foreground='#555')
        self.style.configure('Warn.TLabel', font=('Segoe UI', 9), foreground='#b00')
        self.style.configure('Action.TButton', font=('Segoe UI', 10, 'bold'))
        self.style.configure('Browse.TButton', padding=(5, 2))
        self.style.configure('Progress.Horizontal.TProgressbar', thickness=8)

    def center_window(self):
        self.root.update_idletasks()
        w = 650
        h = 500
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f'{w}x{h}+{x}+{y}')

    def create_widgets(self):
        # Main container with padding
        mainframe = ttk.Frame(self.root, padding=20)
        mainframe.pack(fill=tk.BOTH, expand=True)

        # Title
        ttk.Label(mainframe, text="Universal Code Extractor", style='Title.TLabel').pack(anchor=tk.W, pady=(0, 15))

        # ---- Source directory ----
        src_frame = ttk.LabelFrame(mainframe, text="Source Directory", padding=10)
        src_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(src_frame, text="Folder to extract:", style='Heading.TLabel').grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(src_frame, textvariable=self.source_path, width=50).grid(row=1, column=0, padx=(0, 5))
        ttk.Button(src_frame, text="Browse...", style='Browse.TButton', command=self.browse_source).grid(row=1, column=1)

        # ---- Output settings ----
        out_frame = ttk.LabelFrame(mainframe, text="Output File", padding=10)
        out_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(out_frame, text="Save to folder:", style='Heading.TLabel').grid(row=0, column=0, sticky=tk.W, pady=(0, 2))
        save_dir_frame = ttk.Frame(out_frame)
        save_dir_frame.grid(row=1, column=0, columnspan=2, sticky=tk.EW, pady=(0, 5))
        ttk.Entry(save_dir_frame, textvariable=self.output_dir, width=50).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(save_dir_frame, text="Browse...", style='Browse.TButton', command=self.browse_output_dir).pack(side=tk.RIGHT, padx=(5, 0))

        ttk.Label(out_frame, text="File name:", style='Heading.TLabel').grid(row=2, column=0, sticky=tk.W)
        ttk.Entry(out_frame, textvariable=self.output_filename, width=30).grid(row=2, column=1, sticky=tk.W, padx=(10, 0))

        # ---- Options ----
        opt_frame = ttk.LabelFrame(mainframe, text="Options", padding=10)
        opt_frame.pack(fill=tk.X, pady=(0, 15))

        ttk.Checkbutton(opt_frame, text="Skip binary files (fonts, images, etc.)", variable=self.skip_binary).pack(anchor=tk.W)

        # ---- Progress & Log ----
        self.progress = ttk.Progressbar(mainframe, orient=tk.HORIZONTAL, mode='determinate', style='Progress.Horizontal.TProgressbar')
        self.progress.pack(fill=tk.X, pady=(0, 5))

        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(mainframe, textvariable=self.status_var, style='Status.TLabel')
        status_label.pack(anchor=tk.W)

        # Log area (scrollable)
        log_frame = ttk.LabelFrame(mainframe, text="Warnings / Log", padding=5)
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 5))

        self.log_text = tk.Text(log_frame, height=6, wrap=tk.WORD, state=tk.DISABLED, font=('Consolas', 9))
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # ---- Action buttons ----
        btn_frame = ttk.Frame(mainframe)
        btn_frame.pack(fill=tk.X, pady=(10, 0))

        self.extract_btn = ttk.Button(btn_frame, text="Start Extraction", style='Action.TButton', command=self.start_extraction)
        self.extract_btn.pack(side=tk.LEFT, padx=(0, 10))

        ttk.Button(btn_frame, text="Exit", command=self.root.destroy).pack(side=tk.RIGHT)

    def browse_source(self):
        folder = filedialog.askdirectory(title="Select Source Directory")
        if folder:
            self.source_path.set(folder)
            # Auto-set output dir if not already set
            if not self.output_dir.get():
                self.output_dir.set(folder)

    def browse_output_dir(self):
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_dir.set(folder)

    def log_warning(self, msg):
        """Thread-safe logging to the text widget."""
        self.log_text.configure(state=tk.NORMAL)
        self.log_text.insert(tk.END, msg + "\n")
        self.log_text.see(tk.END)
        self.log_text.configure(state=tk.DISABLED)

    def update_progress(self, current, total):
        """Update progress bar and status from worker thread."""
        percent = (current / total) * 100
        self.progress['value'] = percent
        self.status_var.set(f"Processing file {current} of {total}...")
        self.root.update_idletasks()

    def start_extraction(self):
        # Validate inputs
        src = self.source_path.get().strip()
        if not src or not os.path.isdir(src):
            messagebox.showerror("Error", "Please select a valid source directory.")
            return

        out_dir = self.output_dir.get().strip()
        if not out_dir or not os.path.isdir(out_dir):
            messagebox.showerror("Error", "Please select a valid output folder.")
            return

        fname = self.output_filename.get().strip()
        if not fname:
            messagebox.showerror("Error", "Please enter a file name.")
            return
        if not fname.lower().endswith('.txt'):
            fname += '.txt'   # ensure .txt extension

        output_path = os.path.join(out_dir, fname)

        # Confirm if file exists
        if os.path.exists(output_path):
            if not messagebox.askyesno("Overwrite?", f"'{fname}' already exists. Overwrite?"):
                return

        # Clear log and reset progress
        self.log_text.configure(state=tk.NORMAL)
        self.log_text.delete('1.0', tk.END)
        self.log_text.configure(state=tk.DISABLED)
        self.progress['value'] = 0
        self.status_var.set("Starting...")

        # Disable button during extraction
        self.extraction_running = True
        self.extract_btn.config(state=tk.DISABLED)

        # Run extraction in a separate thread to keep UI responsive
        def worker():
            try:
                result = extract_tree(
                    source_dir=src,
                    output_file=output_path,
                    skip_binary=self.skip_binary.get(),
                    progress_callback=self.update_progress,
                    warn_callback=self.log_warning
                )
                total = result['total']
                skipped = result['skipped_skipped']
                errors = result['errors']

                summary = f"Extraction complete. {total} files processed."
                if skipped:
                    summary += f" {skipped} binary files skipped."
                if errors:
                    summary += f" {len(errors)} read errors."
                self.status_var.set(summary)
                self.log_warning("--- Done ---")
                self.log_warning(f"Output written to: {output_path}")
                messagebox.showinfo("Success", f"Extraction finished!\n\n{summary}\n\nSaved to:\n{output_path}")
            except Exception as e:
                self.status_var.set("Extraction failed.")
                self.log_warning(f"ERROR: {e}")
                messagebox.showerror("Error", f"An error occurred:\n{e}")
            finally:
                self.extraction_running = False
                self.extract_btn.config(state=tk.NORMAL)

        threading.Thread(target=worker, daemon=True).start()

    def on_close(self):
        if self.extraction_running:
            if not messagebox.askyesno("Exit?", "Extraction is in progress. Are you sure you want to exit?"):
                return
        self.root.destroy()

# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = UniversalExtractorApp(root)
    root.mainloop()
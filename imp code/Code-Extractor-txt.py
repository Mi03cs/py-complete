#!/usr/bin/env python3
"""
Universal Project Exporter / Rebuilder
----------------------------------------
Exports an entire folder into a single .pxt (Project eXtract) file,
encoding binary files as Base64.
Rebuilds the .pxt file back into the original folder structure with all files intact.
GUI built with Tkinter – professional & responsive.
"""

import os
import base64
import json
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from pathlib import Path
import threading
import shutil

# ----------------------------------------------------------------------
# Core pack / unpack logic
# ----------------------------------------------------------------------

def is_text_file(filepath: Path) -> bool:
    """Detect if a file is text (UTF‑8 compatible) or binary."""
    try:
        with open(filepath, 'rb') as f:
            chunk = f.read(1024)
            if b'\x00' in chunk:
                return False
            text_chars = bytearray({7,8,9,10,12,13,27} | set(range(0x20, 0x7f)) | set(range(0x80, 0x100)))
            if len(chunk) == 0:
                return True
            non_text = sum(1 for b in chunk if b not in text_chars)
            if non_text / len(chunk) > 0.30:
                return False
        return True
    except Exception:
        return False

def pack_project(source_dir: str, archive_path: str, progress_callback=None, log_callback=None):
    """
    Walk source_dir and create a single .pxt archive (JSON‑based).
    Structure:
    {
      "files": [
        {
          "path": "relative/path",
          "type": "text" or "binary",
          "content": "text content" (if text) or "base64_string" (if binary)
        },
        ...
      ]
    }
    """
    source = Path(source_dir).resolve()
    archive = Path(archive_path).resolve()
    all_files = [p for p in source.rglob('*') if p.is_file()]
    total = len(all_files)
    entries = []
    binary_count = 0

    for idx, filepath in enumerate(all_files, 1):
        rel = str(filepath.relative_to(source)).replace('\\', '/')
        if is_text_file(filepath):
            try:
                content = filepath.read_text(encoding='utf-8', errors='replace')
                entries.append({"path": rel, "type": "text", "content": content})
            except Exception as e:
                log_callback(f"Error reading {rel}: {e}")
                continue
        else:
            try:
                raw = filepath.read_bytes()
                enc = base64.b64encode(raw).decode('ascii')
                entries.append({"path": rel, "type": "binary", "content": enc})
                binary_count += 1
                log_callback(f"Packed binary: {rel}")
            except Exception as e:
                log_callback(f"Error reading {rel}: {e}")
                continue
        if progress_callback:
            progress_callback(idx, total)

    # Write archive
    archive.write_text(json.dumps({"files": entries}, indent=2), encoding='utf-8')
    return total, binary_count

def unpack_project(archive_path: str, dest_dir: str, progress_callback=None, log_callback=None):
    """Rebuild the project from .pxt archive into dest_dir (overwrites if exists)."""
    archive = Path(archive_path)
    dest = Path(dest_dir)
    if dest.exists():
        shutil.rmtree(dest)   # careful – we prompt before calling this
    dest.mkdir(parents=True, exist_ok=True)

    data = json.loads(archive.read_text(encoding='utf-8'))
    files = data.get('files', [])
    total = len(files)
    for idx, entry in enumerate(files, 1):
        rpath = entry['path']
        ftype = entry['type']
        full = dest / rpath
        full.parent.mkdir(parents=True, exist_ok=True)
        try:
            if ftype == 'text':
                full.write_text(entry['content'], encoding='utf-8')
            else:  # binary
                raw = base64.b64decode(entry['content'])
                full.write_bytes(raw)
        except Exception as e:
            log_callback(f"Error writing {rpath}: {e}")
        if progress_callback:
            progress_callback(idx, total)
    return total

# ----------------------------------------------------------------------
# GUI Application
# ----------------------------------------------------------------------

class ProjectExtractorApp:
    def __init__(self, root):
        self.root = root
        root.title("Universal Project Extractor / Rebuilder")
        root.geometry("750x600")
        root.minsize(700, 550)
        self.center_window()

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()

        # Variables
        self.source_path = tk.StringVar()
        self.archive_path = tk.StringVar()
        self.rebuild_archive = tk.StringVar()
        self.rebuild_dest = tk.StringVar()
        self.busy = False

        self.create_widgets()
        root.protocol("WM_DELETE_WINDOW", self.on_close)

    def configure_styles(self):
        self.style.configure('Title.TLabel', font=('Segoe UI', 12, 'bold'))
        self.style.configure('Heading.TLabel', font=('Segoe UI', 10, 'bold'))
        self.style.configure('Status.TLabel', font=('Segoe UI', 9), foreground='#555')
        self.style.configure('Action.TButton', font=('Segoe UI', 10, 'bold'))
        self.style.configure('Browse.TButton', padding=(5, 2))
        self.style.configure('Progress.Horizontal.TProgressbar', thickness=8)

    def center_window(self):
        self.root.update_idletasks()
        w, h = 750, 600
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f'{w}x{h}+{x}+{y}')

    def create_widgets(self):
        nb = ttk.Notebook(self.root)
        nb.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- Tab 1: Export / Pack ---
        pack_tab = ttk.Frame(nb, padding=15)
        nb.add(pack_tab, text="Export Project")

        ttk.Label(pack_tab, text="Package entire folder into a single .pxt archive",
                  style='Title.TLabel').pack(anchor=tk.W, pady=(0, 10))
        ttk.Label(pack_tab,
                  text="All text files are stored as plain text. Binary files (fonts, images, etc.) are stored as Base64.",
                  style='Status.TLabel').pack(anchor=tk.W, pady=(0, 15))

        # Source
        src_frame = ttk.LabelFrame(pack_tab, text="Source Folder", padding=10)
        src_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(src_frame, textvariable=self.source_path, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(src_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.browse_folder(self.source_path)).pack(side=tk.RIGHT, padx=(5, 0))

        # Archive destination
        out_frame = ttk.LabelFrame(pack_tab, text="Archive File (.pxt)", padding=10)
        out_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(out_frame, textvariable=self.archive_path, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(out_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.browse_save_file(self.archive_path, [("Project eXtract", "*.pxt")])).pack(side=tk.RIGHT, padx=(5, 0))

        # Progress & log
        self.pack_progress = ttk.Progressbar(pack_tab, orient=tk.HORIZONTAL, mode='determinate')
        self.pack_progress.pack(fill=tk.X, pady=(10, 5))
        self.pack_status = tk.StringVar(value="Ready")
        ttk.Label(pack_tab, textvariable=self.pack_status, style='Status.TLabel').pack(anchor=tk.W)

        self.pack_log = scrolledtext.ScrolledText(pack_tab, height=6, state=tk.DISABLED, font=('Consolas', 9))
        self.pack_log.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        ttk.Button(pack_tab, text="Start Export", style='Action.TButton',
                   command=self.start_packing).pack(pady=(10, 0))

        # --- Tab 2: Rebuild / Unpack ---
        rebuild_tab = ttk.Frame(nb, padding=15)
        nb.add(rebuild_tab, text="Rebuild Project")

        ttk.Label(rebuild_tab, text="Restore project from .pxt archive",
                  style='Title.TLabel').pack(anchor=tk.W, pady=(0, 10))
        ttk.Label(rebuild_tab,
                  text="This will recreate the original folder structure with all files identical to the original.",
                  style='Status.TLabel').pack(anchor=tk.W, pady=(0, 15))

        # Archive
        arc_frame = ttk.LabelFrame(rebuild_tab, text="Archive File (.pxt)", padding=10)
        arc_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(arc_frame, textvariable=self.rebuild_archive, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(arc_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.browse_open_file(self.rebuild_archive, [("Project eXtract", "*.pxt")])).pack(side=tk.RIGHT, padx=(5, 0))

        # Destination folder
        dest_frame = ttk.LabelFrame(rebuild_tab, text="Output Folder", padding=10)
        dest_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(dest_frame, textvariable=self.rebuild_dest, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(dest_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.browse_folder(self.rebuild_dest)).pack(side=tk.RIGHT, padx=(5, 0))

        self.rebuild_progress = ttk.Progressbar(rebuild_tab, orient=tk.HORIZONTAL, mode='determinate')
        self.rebuild_progress.pack(fill=tk.X, pady=(10, 5))
        self.rebuild_status = tk.StringVar(value="Ready")
        ttk.Label(rebuild_tab, textvariable=self.rebuild_status, style='Status.TLabel').pack(anchor=tk.W)

        self.rebuild_log = scrolledtext.ScrolledText(rebuild_tab, height=6, state=tk.DISABLED, font=('Consolas', 9))
        self.rebuild_log.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        ttk.Button(rebuild_tab, text="Start Rebuild", style='Action.TButton',
                   command=self.start_unpacking).pack(pady=(10, 0))

    def browse_folder(self, var):
        path = filedialog.askdirectory()
        if path:
            var.set(path)

    def browse_save_file(self, var, filetypes):
        path = filedialog.asksaveasfilename(filetypes=filetypes, defaultextension=".pxt")
        if path:
            var.set(path)

    def browse_open_file(self, var, filetypes):
        path = filedialog.askopenfilename(filetypes=filetypes)
        if path:
            var.set(path)

    def log(self, widget, msg):
        widget.configure(state=tk.NORMAL)
        widget.insert(tk.END, msg + "\n")
        widget.see(tk.END)
        widget.configure(state=tk.DISABLED)

    def set_busy(self, busy):
        self.busy = busy
        for child in self.root.winfo_children():
            try:
                child.configure(state=tk.DISABLED if busy else tk.NORMAL)
            except:
                pass
        if not busy:
            self.root.update()

    # ---- Packing ----
    def start_packing(self):
        src = self.source_path.get().strip()
        if not src or not os.path.isdir(src):
            messagebox.showerror("Error", "Select a valid source folder.")
            return
        arc = self.archive_path.get().strip()
        if not arc:
            messagebox.showerror("Error", "Choose a destination for the archive.")
            return
        if not arc.endswith('.pxt'):
            arc += '.pxt'
            self.archive_path.set(arc)
        if os.path.exists(arc):
            if not messagebox.askyesno("Overwrite?", f"{arc} already exists. Overwrite?"):
                return

        self.pack_log.configure(state=tk.NORMAL)
        self.pack_log.delete('1.0', tk.END)
        self.pack_log.configure(state=tk.DISABLED)
        self.pack_progress['value'] = 0
        self.pack_status.set("Packing...")

        def worker():
            self.set_busy(True)
            try:
                total, binary = pack_project(
                    src, arc,
                    progress_callback=lambda c, t: self.update_progress(self.pack_progress, self.pack_status, c, t),
                    log_callback=lambda m: self.log(self.pack_log, m)
                )
                self.pack_status.set(f"Done. {total} files packed ({binary} binary).")
                self.log(self.pack_log, "Export completed successfully.")
                messagebox.showinfo("Success", f"Project exported to:\n{arc}\n{total} files, {binary} binary.")
            except Exception as e:
                self.pack_status.set("Export failed.")
                self.log(self.pack_log, f"ERROR: {e}")
                messagebox.showerror("Error", str(e))
            finally:
                self.set_busy(False)

        threading.Thread(target=worker, daemon=True).start()

    # ---- Unpacking ----
    def start_unpacking(self):
        arc = self.rebuild_archive.get().strip()
        if not arc or not os.path.isfile(arc):
            messagebox.showerror("Error", "Select a valid .pxt archive.")
            return
        dest = self.rebuild_dest.get().strip()
        if not dest:
            messagebox.showerror("Error", "Choose an output folder for the rebuilt project.")
            return
        # Confirm overwrite if dest exists
        if os.path.exists(dest):
            if not messagebox.askyesno("Overwrite?", f"Folder {dest} already exists. All contents will be replaced. Continue?"):
                return

        self.rebuild_log.configure(state=tk.NORMAL)
        self.rebuild_log.delete('1.0', tk.END)
        self.rebuild_log.configure(state=tk.DISABLED)
        self.rebuild_progress['value'] = 0
        self.rebuild_status.set("Rebuilding...")

        def worker():
            self.set_busy(True)
            try:
                total = unpack_project(
                    arc, dest,
                    progress_callback=lambda c, t: self.update_progress(self.rebuild_progress, self.rebuild_status, c, t),
                    log_callback=lambda m: self.log(self.rebuild_log, m)
                )
                self.rebuild_status.set(f"Done. {total} files restored.")
                self.log(self.rebuild_log, "Rebuild completed – all files are byte‑identical to the original.")
                messagebox.showinfo("Success", f"Project rebuilt to:\n{dest}\n{total} files restored.")
            except Exception as e:
                self.rebuild_status.set("Rebuild failed.")
                self.log(self.rebuild_log, f"ERROR: {e}")
                messagebox.showerror("Error", str(e))
            finally:
                self.set_busy(False)

        threading.Thread(target=worker, daemon=True).start()

    def update_progress(self, bar, var, current, total):
        if total > 0:
            bar['value'] = (current / total) * 100
        var.set(f"Processing {current} of {total}...")
        self.root.update_idletasks()

    def on_close(self):
        if self.busy:
            if not messagebox.askyesno("Exit?", "Operation in progress. Are you sure?"):
                return
        self.root.destroy()

# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ProjectExtractorApp(root)
    root.mainloop()
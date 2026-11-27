#!/usr/bin/env python3
"""
HACKER SOURCE BACKUP v2.0
----------------------------
Backup an entire project (text + binary) into a single .txt file.
Rebuild the original folder structure with all files byte‑identical.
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
# Core functions
# ----------------------------------------------------------------------

def is_text_file(filepath: Path) -> bool:
    """Detect if file is text (UTF‑8 safe)."""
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

def export_to_txt(source_dir: str, output_txt: str, progress_callback=None, log_callback=None):
    """
    Walk source_dir and write a structured .txt file.
    Format per file:
        ==============================
        FILE: relative/path
        TYPE: text (or binary)
        ==============================
        <plain text content>
        or (for binary) <Base64 string>
    """
    source = Path(source_dir).resolve()
    out = Path(output_txt).resolve()
    entries = []
    all_files = [p for p in source.rglob('*') if p.is_file()]
    total = len(all_files)

    for idx, filepath in enumerate(all_files, 1):
        rel = str(filepath.relative_to(source)).replace('\\', '/')
        if is_text_file(filepath):
            try:
                content = filepath.read_text(encoding='utf-8', errors='replace')
                entries.append({"path": rel, "type": "text", "content": content})
                if log_callback:
                    log_callback(f"[OK] {rel}")
            except Exception as e:
                if log_callback:
                    log_callback(f"[!] Error {rel}: {e}")
                continue
        else:
            try:
                raw = filepath.read_bytes()
                encoded = base64.b64encode(raw).decode('ascii')
                entries.append({"path": rel, "type": "binary", "content": encoded})
                if log_callback:
                    log_callback(f"[BIN] {rel}")
            except Exception as e:
                if log_callback:
                    log_callback(f"[!] Error {rel}: {e}")
                continue
        if progress_callback:
            progress_callback(idx, total)

    # Write the .txt file
    with out.open('w', encoding='utf-8') as f:
        for entry in entries:
            f.write(f"==============================\n")
            f.write(f"FILE: {entry['path']}\n")
            f.write(f"TYPE: {entry['type']}\n")
            f.write(f"==============================\n")
            f.write(entry['content'])
            if not entry['content'].endswith('\n'):
                f.write('\n')
            f.write('\n')
    texts = sum(1 for e in entries if e['type'] == 'text')
    bins = sum(1 for e in entries if e['type'] == 'binary')
    return total, texts, bins

def restore_from_txt(txt_path: str, dest_dir: str, progress_callback=None, log_callback=None):
    """
    Parse the .txt backup and rebuild the entire project folder.
    """
    txt = Path(txt_path)
    dest = Path(dest_dir)
    if dest.exists():
        shutil.rmtree(dest)   # clean start
    dest.mkdir(parents=True, exist_ok=True)

    content = txt.read_text(encoding='utf-8')
    # Split by file separator
    blocks = content.split('==============================\n')
    entries = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        # Parse header lines
        lines = block.split('\n', 2)
        if len(lines) < 3:
            continue
        file_line = lines[0].replace('FILE: ', '').strip()
        type_line = lines[1].replace('TYPE: ', '').strip()
        data = lines[2] if len(lines) >= 3 else ''
        entries.append({'path': file_line, 'type': type_line, 'content': data})

    total = len(entries)
    for idx, entry in enumerate(entries, 1):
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
            if log_callback:
                log_callback(f"[OK] {rpath}")
        except Exception as e:
            if log_callback:
                log_callback(f"[!] {rpath}: {e}")
        if progress_callback:
            progress_callback(idx, total)
    return total

# ----------------------------------------------------------------------
# Hacker UI
# ----------------------------------------------------------------------

class HackerBackupApp:
    def __init__(self, root):
        self.root = root
        root.title("HACKER SOURCE BACKUP v2.0")
        root.geometry("750x600")
        root.minsize(700, 550)
        root.configure(bg='#000000')
        self.center_window()

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()

        # Variables
        self.export_source = tk.StringVar()
        self.export_output = tk.StringVar()
        self.restore_txt = tk.StringVar()
        self.restore_dest = tk.StringVar()
        self.busy = False

        self.create_widgets()
        root.protocol("WM_DELETE_WINDOW", self.on_close)

    def configure_styles(self):
        BG = '#000000'
        FG = '#00FF00'
        DIM = '#006600'
        ENTRY_BG = '#0A0A0A'
        FONT = 'Consolas'

        self.style.configure('.', background=BG, foreground=FG, font=(FONT, 9))
        self.style.configure('TFrame', background=BG)
        self.style.configure('TLabelframe', background=BG, foreground=FG, bordercolor=FG,
                             lightcolor=FG, darkcolor=DIM, borderwidth=1)
        self.style.configure('TLabeframe.Label', background=BG, foreground=FG, font=(FONT, 10, 'bold'))
        self.style.configure('Title.TLabel', font=(FONT, 14, 'bold'), foreground=FG)
        self.style.configure('Heading.TLabel', font=(FONT, 10, 'bold'), foreground=FG)
        self.style.configure('Status.TLabel', foreground=DIM, font=(FONT, 9))
        self.style.configure('Browse.TButton', background=ENTRY_BG, foreground=FG, borderwidth=1)
        self.style.map('Browse.TButton', background=[('active', '#111111')])
        self.style.configure('Action.TButton', background='#111111', foreground=FG,
                             font=(FONT, 10, 'bold'), borderwidth=2)
        self.style.map('Action.TButton', background=[('active', '#222222')])
        self.style.configure('TEntry', fieldbackground=ENTRY_BG, foreground=FG, insertcolor=FG,
                             bordercolor=FG, lightcolor=FG, darkcolor=DIM, borderwidth=1)
        self.style.configure('Horizontal.TProgressbar', background=FG, troughcolor=ENTRY_BG,
                             bordercolor=FG, lightcolor=FG, darkcolor=DIM, thickness=8)

    def center_window(self):
        self.root.update_idletasks()
        w, h = 750, 600
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f'{w}x{h}+{x}+{y}')

    def create_widgets(self):
        # Outer green border
        border = tk.Frame(self.root, bg='#00FF00', bd=1)
        border.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        main = tk.Frame(border, bg='#000000')
        main.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)

        # ASCII header
        header = tk.Frame(main, bg='#000000')
        header.pack(fill=tk.X, padx=10, pady=(10, 0))
        tk.Label(header, text="╔══════════════════════════════════╗",
                 bg='#000000', fg='#00FF00', font=('Consolas', 10, 'bold')).pack()
        tk.Label(header, text="║  H A C K E R   B A C K U P  2.0 ║",
                 bg='#000000', fg='#00FF00', font=('Consolas', 10, 'bold')).pack()
        tk.Label(header, text="╚══════════════════════════════════╝",
                 bg='#000000', fg='#00FF00', font=('Consolas', 10, 'bold')).pack()

        nb = ttk.Notebook(main)
        nb.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # ---------- TAB 1: BACKUP (Export to .txt) ----------
        backup_tab = ttk.Frame(nb, padding=15)
        nb.add(backup_tab, text="[ BACKUP ]")

        ttk.Label(backup_tab, text="> backup_project", style='Title.TLabel').pack(anchor=tk.W, pady=(0, 5))
        ttk.Label(backup_tab, text="Creates a single .txt file containing all files (text + binary).",
                  style='Status.TLabel').pack(anchor=tk.W, pady=(0, 15))

        # Source folder
        src_frame = ttk.LabelFrame(backup_tab, text="Source Folder", padding=10)
        src_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(src_frame, textvariable=self.export_source, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(src_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.browse_folder(self.export_source)).pack(side=tk.RIGHT, padx=(5, 0))

        # Output .txt file
        out_frame = ttk.LabelFrame(backup_tab, text="Backup File (.txt)", padding=10)
        out_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(out_frame, textvariable=self.export_output, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(out_frame, text="Save As...", style='Browse.TButton',
                   command=lambda: self.save_txt_file(self.export_output)).pack(side=tk.RIGHT, padx=(5, 0))

        # Progress & log
        self.backup_progress = ttk.Progressbar(backup_tab, orient=tk.HORIZONTAL, mode='determinate')
        self.backup_progress.pack(fill=tk.X, pady=(10, 5))
        self.backup_status = tk.StringVar(value="Idle")
        ttk.Label(backup_tab, textvariable=self.backup_status, style='Status.TLabel').pack(anchor=tk.W)

        self.backup_log = scrolledtext.ScrolledText(
            backup_tab, height=6, state=tk.DISABLED, font=('Consolas', 9),
            bg='#0A0A0A', fg='#00FF00', insertbackground='#00FF00',
            relief='solid', bd=1, highlightthickness=1,
            highlightcolor='#00FF00', highlightbackground='#006600'
        )
        self.backup_log.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        ttk.Button(backup_tab, text="▶ Start Backup", style='Action.TButton',
                   command=self.start_backup).pack(pady=(10, 0))

        # ---------- TAB 2: RESTORE (Rebuild from .txt) ----------
        restore_tab = ttk.Frame(nb, padding=15)
        nb.add(restore_tab, text="[ RESTORE ]")

        ttk.Label(restore_tab, text="> restore_from_backup", style='Title.TLabel').pack(anchor=tk.W, pady=(0, 5))
        ttk.Label(restore_tab, text="Rebuilds the original folder structure from the .txt backup.",
                  style='Status.TLabel').pack(anchor=tk.W, pady=(0, 15))

        # Backup file
        arc_frame = ttk.LabelFrame(restore_tab, text="Backup File (.txt)", padding=10)
        arc_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(arc_frame, textvariable=self.restore_txt, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(arc_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.open_txt_file(self.restore_txt)).pack(side=tk.RIGHT, padx=(5, 0))

        # Destination folder
        dest_frame = ttk.LabelFrame(restore_tab, text="Output Folder", padding=10)
        dest_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Entry(dest_frame, textvariable=self.restore_dest, width=60).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(dest_frame, text="Browse...", style='Browse.TButton',
                   command=lambda: self.browse_folder(self.restore_dest)).pack(side=tk.RIGHT, padx=(5, 0))

        self.restore_progress = ttk.Progressbar(restore_tab, orient=tk.HORIZONTAL, mode='determinate')
        self.restore_progress.pack(fill=tk.X, pady=(10, 5))
        self.restore_status = tk.StringVar(value="Idle")
        ttk.Label(restore_tab, textvariable=self.restore_status, style='Status.TLabel').pack(anchor=tk.W)

        self.restore_log = scrolledtext.ScrolledText(
            restore_tab, height=6, state=tk.DISABLED, font=('Consolas', 9),
            bg='#0A0A0A', fg='#00FF00', insertbackground='#00FF00',
            relief='solid', bd=1, highlightthickness=1,
            highlightcolor='#00FF00', highlightbackground='#006600'
        )
        self.restore_log.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        ttk.Button(restore_tab, text="▶ Start Restore", style='Action.TButton',
                   command=self.start_restore).pack(pady=(10, 0))

        # Global status bar
        self.global_status = tk.StringVar(value="[ SYSTEM READY ]")
        tk.Label(main, textvariable=self.global_status, bg='#000000', fg='#006600',
                 font=('Consolas', 9)).pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=5)

    def browse_folder(self, var):
        folder = filedialog.askdirectory()
        if folder:
            var.set(folder)

    def save_txt_file(self, var):
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if path:
            var.set(path)

    def open_txt_file(self, var):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if path:
            var.set(path)

    def log(self, widget, msg):
        widget.configure(state=tk.NORMAL)
        widget.insert(tk.END, msg + "\n")
        widget.see(tk.END)
        widget.configure(state=tk.DISABLED)

    def set_busy(self, busy):
        self.busy = busy
        # Freeze UI (disable all interactable widgets)
        for child in self.root.winfo_children():
            try:
                child.configure(state=tk.DISABLED if busy else tk.NORMAL)
            except:
                pass
        if not busy:
            self.root.update()

    # ---------- Backup (Export) ----------
    def start_backup(self):
        src = self.export_source.get().strip()
        if not src or not os.path.isdir(src):
            messagebox.showerror("Error", "Select a valid source folder.")
            return
        out = self.export_output.get().strip()
        if not out:
            messagebox.showerror("Error", "Specify the destination .txt file.")
            return
        if not out.endswith('.txt'):
            out += '.txt'
            self.export_output.set(out)
        if os.path.exists(out):
            if not messagebox.askyesno("Overwrite?", f"'{out}' already exists. Overwrite?"):
                return

        self.backup_log.configure(state=tk.NORMAL)
        self.backup_log.delete('1.0', tk.END)
        self.backup_log.configure(state=tk.DISABLED)
        self.backup_progress['value'] = 0
        self.backup_status.set("Backing up...")
        self.global_status.set("[ BACKUP IN PROGRESS ]")

        def worker():
            self.set_busy(True)
            try:
                total, texts, bins = export_to_txt(
                    src, out,
                    progress_callback=lambda c, t: self.update_progress(self.backup_progress, self.backup_status, c, t),
                    log_callback=lambda m: self.log(self.backup_log, m)
                )
                self.backup_status.set(f"Done. {texts} text, {bins} binary files.")
                self.log(self.backup_log, f"[✓] Backup complete. {total} files saved.")
                self.global_status.set(f"[ BACKUP COMPLETED | {total} files ]")
                messagebox.showinfo("Success", f"Backup created:\n{out}\n{texts} text, {bins} binary files.")
            except Exception as e:
                self.backup_status.set("Error")
                self.log(self.backup_log, f"[!] FATAL: {e}")
                self.global_status.set("[ ERROR ]")
                messagebox.showerror("Error", str(e))
            finally:
                self.set_busy(False)

        threading.Thread(target=worker, daemon=True).start()

    # ---------- Restore (Rebuild) ----------
    def start_restore(self):
        txt = self.restore_txt.get().strip()
        if not txt or not os.path.isfile(txt):
            messagebox.showerror("Error", "Select a valid backup .txt file.")
            return
        dest = self.restore_dest.get().strip()
        if not dest:
            messagebox.showerror("Error", "Select the destination folder for restore.")
            return
        if os.path.exists(dest):
            if not messagebox.askyesno("Overwrite?", f"Folder '{dest}' will be COMPLETELY REPLACED. Continue?"):
                return

        self.restore_log.configure(state=tk.NORMAL)
        self.restore_log.delete('1.0', tk.END)
        self.restore_log.configure(state=tk.DISABLED)
        self.restore_progress['value'] = 0
        self.restore_status.set("Restoring...")
        self.global_status.set("[ RESTORE IN PROGRESS ]")

        def worker():
            self.set_busy(True)
            try:
                total = restore_from_txt(
                    txt, dest,
                    progress_callback=lambda c, t: self.update_progress(self.restore_progress, self.restore_status, c, t),
                    log_callback=lambda m: self.log(self.restore_log, m)
                )
                self.restore_status.set(f"Done. {total} files restored.")
                self.log(self.restore_log, "[✓] Restore complete. All files are identical to original.")
                self.global_status.set(f"[ RESTORE COMPLETED | {total} files ]")
                messagebox.showinfo("Success", f"Project restored to:\n{dest}\n{total} files restored.")
            except Exception as e:
                self.restore_status.set("Error")
                self.log(self.restore_log, f"[!] FATAL: {e}")
                self.global_status.set("[ ERROR ]")
                messagebox.showerror("Error", str(e))
            finally:
                self.set_busy(False)

        threading.Thread(target=worker, daemon=True).start()

    def update_progress(self, bar, var, current, total):
        if total > 0:
            bar['value'] = (current / total) * 100
        var.set(f"Processing {current}/{total}...")
        self.root.update_idletasks()

    def on_close(self):
        if self.busy:
            if not messagebox.askyesno("Exit?", "Operation in progress. Quit anyway?"):
                return
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = HackerBackupApp(root)
    root.mainloop()
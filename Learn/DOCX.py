#!/usr/bin/env python3
"""
docx_live_inspector_with_report.py
Professional, colorized, real-time inspector for python-docx (or any module)
— with automatic Word report generation.
"""

import importlib
import inspect
import argparse
import os
import time
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

console = Console()

# -------------------- Utility --------------------
def safe_getattr(obj, name):
    try:
        return getattr(obj, name)
    except Exception as e:
        return f"<error: {e}>"

def short(s, length=120):
    s = str(s)
    return s if len(s) <= length else s[:length] + "…"

def format_sig(obj):
    try:
        return str(inspect.signature(obj))
    except Exception:
        return "()"

def find_module_file(mod):
    return getattr(mod, "__file__", None)

# -------------------- Inspection Logic --------------------
def inspect_docx_module(module_name="docx", private=False):
    """Return inspection data as list of dicts."""
    try:
        mod = importlib.import_module(module_name)
    except Exception as e:
        console.print(f"[red]Error importing {module_name}: {e}[/red]")
        return []

    importlib.reload(mod)
    names = dir(mod)
    if not private:
        names = [n for n in names if not n.startswith("_")]

    data = []
    for name in names:
        obj = safe_getattr(mod, name)
        t = type(obj).__name__
        info = {"name": name, "type": t, "doc": "", "extra": ""}
        if inspect.isclass(obj):
            info["doc"] = inspect.getdoc(obj) or ""
            methods = [m for m, _ in inspect.getmembers(obj, predicate=inspect.isfunction) if not m.startswith("_")]
            info["extra"] = f"Methods: {len(methods)}"
        elif inspect.isfunction(obj) or inspect.isbuiltin(obj):
            info["doc"] = inspect.getdoc(obj) or ""
            info["extra"] = format_sig(obj)
        elif inspect.ismodule(obj):
            info["extra"] = "Submodule"
        else:
            val = short(obj)
            info["extra"] = val
        data.append(info)
    return data

# -------------------- Console Table --------------------
def render_table(data, title="python-docx Introspection"):
    """Render a Rich table of module data."""
    table = Table(title=title, expand=True, box=box.SIMPLE_HEAVY)
    table.add_column("Name", style="cyan bold", no_wrap=True)
    table.add_column("Type", style="green")
    table.add_column("Details / Signature", style="yellow")
    table.add_column("Docstring (short)", style="white")

    for item in data:
        table.add_row(
            item["name"],
            item["type"],
            short(item["extra"], 60),
            short(item["doc"].split("\n")[0] if item["doc"] else "—", 80)
        )
    return table

# -------------------- Word Export --------------------
def export_to_docx(data, module_name="docx"):
    """Save module data into a Word file."""
    doc = Document()
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(10)

    title = doc.add_heading(f"Python Module Report: {module_name}", 0)
    title.style.font.size = Pt(16)

    doc.add_paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    doc.add_paragraph(f"Total Members: {len(data)}\n")

    table = doc.add_table(rows=1, cols=4)
    table.style = "Light Grid Accent 1"
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Name"
    hdr_cells[1].text = "Type"
    hdr_cells[2].text = "Details / Signature"
    hdr_cells[3].text = "Docstring (Short)"

    for item in data:
        row_cells = table.add_row().cells
        row_cells[0].text = item["name"]
        row_cells[1].text = item["type"]
        row_cells[2].text = short(item["extra"], 80)
        row_cells[3].text = short(item["doc"].split("\n")[0] if item["doc"] else "—", 200)

    filename = f"{module_name}_inspection_report.docx"
    doc.save(filename)
    console.print(f"[green]✅ Word report saved as:[/green] [bold]{filename}[/bold]")

# -------------------- Watch Mode --------------------
def watch_module(module_name="docx", interval=5.0, private=False):
    """Watch mode for real-time refresh."""
    mod_file = None

    try:
        mod = importlib.import_module(module_name)
        mod_file = find_module_file(mod)
        if not mod_file or not os.path.exists(mod_file):
            console.print(f"[yellow]No source file found for {module_name}. Watching disabled.[/yellow]")
            return
    except Exception as e:
        console.print(f"[red]Error loading module: {e}[/red]")
        return

    last_mtime = os.path.getmtime(mod_file)

    while True:
        os.system("cls" if os.name == "nt" else "clear")
        console.rule(f"[bold blue]{module_name} Module Inspector[/bold blue]")
        data = inspect_docx_module(module_name, private=private)
        table = render_table(data, title=f"{module_name} — {len(data)} members")
        console.print(table)
        console.print(Panel(Text(f"Last refresh: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\nWatching: {mod_file}", style="dim")))

        # save report each refresh
        export_to_docx(data, module_name)

        time.sleep(interval)
        try:
            new_mtime = os.path.getmtime(mod_file)
            if new_mtime != last_mtime:
                last_mtime = new_mtime
                importlib.invalidate_caches()
                console.print("[green]\nDetected change — reloading module...[/green]")
        except KeyboardInterrupt:
            console.print("\n[yellow]Stopped watching.[/yellow]")
            break
        except Exception:
            pass

# -------------------- Main --------------------
def main():
    parser = argparse.ArgumentParser(description="Real-time inspector for python-docx with Word report.")
    parser.add_argument("--module", "-m", default="docx", help="Module name to inspect (default: docx)")
    parser.add_argument("--watch", "-w", action="store_true", help="Enable real-time watch mode")
    parser.add_argument("--interval", "-i", type=float, default=5.0, help="Refresh interval seconds (default: 5)")
    parser.add_argument("--private", "-p", action="store_true", help="Include private attributes")
    args = parser.parse_args()

    if args.watch:
        watch_module(args.module, args.interval, args.private)
    else:
        data = inspect_docx_module(args.module, args.private)
        console.print(render_table(data, title=f"{args.module} — {len(data)} members"))
        export_to_docx(data, args.module)

if __name__ == "__main__":
    main()

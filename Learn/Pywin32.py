"""
pywin32_full_demo.py
Interactive program demonstrating 11 core pywin32 modules.
Safe, educational, and commented.

Requirements:
    pip install pywin32
"""

import os, time, sys
import win32api, win32con

# Import modules safely (some may not exist on all Windows)
try:
    import win32com.client
    import win32clipboard
    import win32gui
    import win32serviceutil
    import win32evtlog, win32evtlogutil
    import win32process
    import win32net
    import win32security
    import pythoncom
except Exception as e:
    print("Some pywin32 submodules failed to import:", e)


# ------------- MODULE 1: win32api -------------
def test_win32api():
    print("\n[1] Testing win32api module...\n")
    try:
        print("Computer:", win32api.GetComputerName())
        print("User:", win32api.GetUserName())
        print("Drives:", win32api.GetLogicalDriveStrings().split('\x00')[:-1])
    except Exception as e:
        print("System info error:", e)

    test_path = os.path.join(os.environ.get("TEMP", "C:\\Temp"), "pywin32_demo.txt")
    try:
        with open(test_path, "w") as f:
            f.write("pywin32 demo")
        print("Created test file:", test_path)
        win32api.SetFileAttributes(test_path, win32con.FILE_ATTRIBUTE_HIDDEN)
        print("File hidden.")
        win32api.SetFileAttributes(test_path, win32con.FILE_ATTRIBUTE_NORMAL)
        print("File restored to normal.")
    except Exception as e:
        print("File attribute error:", e)

    try:
        res = win32api.MessageBox(0, "Hello from win32api!\nProceed?", "Demo", win32con.MB_OKCANCEL)
        print("MessageBox result:", res)
    except Exception as e:
        print("MessageBox error:", e)


# ------------- MODULE 2: win32com.client -------------
def test_win32com():
    print("\n[2] Testing win32com.client (Office automation)...\n")
    try:
        excel = win32com.client.Dispatch("Excel.Application")
        excel.Visible = False
        wb = excel.Workbooks.Add()
        ws = wb.Worksheets(1)
        ws.Cells(1, 1).Value = "pywin32 Excel Demo"
        out = os.path.join(os.environ.get("TEMP", "C:\\Temp"), "pywin32_excel.xlsx")
        wb.SaveAs(out)
        wb.Close(False)
        excel.Quit()
        print("Excel file saved to:", out)
    except Exception as e:
        print("Excel test skipped:", e)

    try:
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        doc = word.Documents.Add()
        doc.Content.Text = "pywin32 Word demo."
        out_doc = os.path.join(os.environ.get("TEMP", "C:\\Temp"), "pywin32_word.docx")
        doc.SaveAs(out_doc)
        doc.Close(False)
        word.Quit()
        print("Word document saved to:", out_doc)
    except Exception as e:
        print("Word test skipped:", e)

    try:
        outlook = win32com.client.Dispatch("Outlook.Application")
        mail = outlook.CreateItem(0)
        mail.Subject = "pywin32 Test"
        mail.Body = "This is a pywin32 Outlook email demo."
        mail.Display(False)
        print("Outlook mail created (displayed, not sent).")
    except Exception as e:
        print("Outlook test skipped:", e)


# ------------- MODULE 3: win32clipboard -------------
def test_win32clipboard():
    print("\n[3] Testing win32clipboard...\n")
    try:
        win32clipboard.OpenClipboard()
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText("Hello from pywin32 clipboard!")
        win32clipboard.CloseClipboard()
        print("Clipboard text set successfully.")
    except Exception as e:
        print("SetClipboardText error:", e)

    try:
        win32clipboard.OpenClipboard()
        text = win32clipboard.GetClipboardData()
        win32clipboard.CloseClipboard()
        print("Clipboard contents read:", text)
    except Exception as e:
        print("GetClipboardData error:", e)


# ------------- MODULE 4: win32gui -------------
def test_win32gui():
    print("\n[4] Testing win32gui...\n")
    import win32gui
    def enum_handler(hwnd, ctx):
        if win32gui.IsWindowVisible(hwnd):
            text = win32gui.GetWindowText(hwnd)
            if text:
                print("Window:", text)
    try:
        print("Listing first few visible windows:")
        win32gui.EnumWindows(enum_handler, None)
    except Exception as e:
        print("EnumWindows error:", e)

    try:
        win32gui.MessageBox(None, "Hello from win32gui!", "Demo Box", win32con.MB_OK)
    except Exception as e:
        print("MessageBox error:", e)


# ------------- MODULE 5: win32con -------------
def test_win32con():
    print("\n[5] Testing win32con constants...\n")
    print("VK_RETURN =", win32con.VK_RETURN)
    print("WM_CLOSE =", win32con.WM_CLOSE)
    print("MB_YESNO =", win32con.MB_YESNO)
    try:
        res = win32api.MessageBox(0, "Do you like pywin32?", "Question", win32con.MB_YESNO)
        print("Response code:", res)
    except Exception as e:
        print("MessageBox error:", e)


# ------------- MODULE 6: win32serviceutil -------------
def test_win32service():
    print("\n[6] Testing win32serviceutil...\n")
    svc = "Spooler"
    try:
        status = win32serviceutil.QueryServiceStatus(svc)
        print(f"{svc} service status tuple:", status)
    except Exception as e:
        print("Service status error:", e)
    print("Service start/stop examples commented for safety.")


# ------------- MODULE 7: win32evtlog -------------
def test_win32evtlog():
    print("\n[7] Testing win32evtlog...\n")
    try:
        h = win32evtlog.OpenEventLog("localhost", "Application")
        events = win32evtlog.ReadEventLog(h, win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ, 0)
        for e in events[:5]:
            print("Event:", e.SourceName, "| ID:", e.EventID)
        win32evtlog.CloseEventLog(h)
    except Exception as e:
        print("Event log read error:", e)
    try:
        win32evtlogutil.ReportEvent("Application", 1000, eventType=win32evtlog.EVENTLOG_INFORMATION_TYPE, strings=["pywin32 custom event"])
        print("Custom event written (if allowed).")
    except Exception as e:
        print("ReportEvent error:", e)


# ------------- MODULE 8: win32process -------------
def test_win32process():
    print("\n[8] Testing win32process...\n")
    try:
        startup = win32process.STARTUPINFO()
        proc = win32process.CreateProcess(None, "notepad.exe", None, None, False, 0, None, None, startup)
        print("Notepad started, PID:", proc[2])
        time.sleep(2)
        print("Notepad process example done.")
    except Exception as e:
        print("CreateProcess error:", e)

    try:
        pids = win32process.EnumProcesses()
        print("Active processes (first 10):", pids[:10])
    except Exception as e:
        print("EnumProcesses error:", e)


# ------------- MODULE 9: win32net -------------
def test_win32net():
    print("\n[9] Testing win32net...\n")
    try:
        users, total, resume = win32net.NetUserEnum(None, 0)
        print("Local users:", [u['name'] for u in users[:5]])
    except Exception as e:
        print("NetUserEnum error:", e)
    try:
        shares, total, resume = win32net.NetShareEnum(None, 2)
        print("Shares:", [s['netname'] for s in shares[:5]])
    except Exception as e:
        print("NetShareEnum error:", e)


# ------------- MODULE 10: win32security -------------
def test_win32security():
    print("\n[10] Testing win32security...\n")
    try:
        sid, dom, typ = win32security.LookupAccountName(None, "Administrator")
        print("Administrator SID:", sid)
    except Exception as e:
        print("LookupAccountName error:", e)
    try:
        path = os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "System32")
        sd = win32security.GetFileSecurity(path, win32security.OWNER_SECURITY_INFORMATION)
        owner = sd.GetSecurityDescriptorOwner()
        name, dom, typ = win32security.LookupAccountSid(None, owner)
        print("Owner of System32:", dom + "\\" + name)
    except Exception as e:
        print("File security read error:", e)


# ------------- MODULE 11: pythoncom -------------
def test_pythoncom():
    print("\n[11] Testing pythoncom...\n")
    try:
        pythoncom.CoInitialize()
        print("COM initialized.")
        clsid = pythoncom.ClsidFromProgID("Excel.Application")
        print("Excel CLSID:", clsid)
        pythoncom.CoUninitialize()
        print("COM uninitialized.")
    except Exception as e:
        print("pythoncom test error:", e)


# ---------------- Main Menu ----------------
modules = {
    "1": test_win32api,
    "2": test_win32com,
    "3": test_win32clipboard,
    "4": test_win32gui,
    "5": test_win32con,
    "6": test_win32service,
    "7": test_win32evtlog,
    "8": test_win32process,
    "9": test_win32net,
    "10": test_win32security,
    "11": test_pythoncom,
}

def main():
    print("\n=== PyWin32 Mega Demo ===")
    for k, func in modules.items():
        print(f"{k}. {func.__name__.replace('test_', '')}")
    choice = input("\nSelect module number to test (1–11): ").strip()
    if choice in modules:
        modules[choice]()
    else:
        print("Invalid selection.")
    print("\nDemo complete. Exiting...")

if __name__ == "__main__":
    main()

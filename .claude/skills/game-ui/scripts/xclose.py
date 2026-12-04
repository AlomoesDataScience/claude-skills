#!/usr/bin/env python3
"""xclose.py [--display :5] NAME | --list : ask every top window whose title contains NAME to close, as the window's X button does
(a WM_DELETE_WINDOW message), so the app runs its normal close path. For screens with no window manager (bgplay's
Xephyr). Made 2026-12-02 for the user's rule: "if I open anything and close it and stuff is still running that's a problem"
(check: close the window, then pgrep the process). Prints the windows it asked. Exit 1 if none matched.
Seen 2026-12-02: the Avalonia viewer on Xephyr lists only WM_COLORMAP_WINDOWS in WM_PROTOCOLS and ignores this; for it,
`xkill -display :5 -id WID` is what a window manager would do (the process exits; its Closed handlers do not run)."""
import ctypes, ctypes.util, os, sys

args = sys.argv[1:]
disp = os.environ.get("DISPLAY", ":5")
if args[:1] == ["--display"]: disp, args = args[1], args[2:]
if not args: sys.exit(__doc__)
listing = args[0] == "--list"
name = args[0].encode()

X = ctypes.cdll.LoadLibrary(ctypes.util.find_library("X11"))
X.XOpenDisplay.restype = ctypes.c_void_p
X.XDefaultRootWindow.restype = ctypes.c_ulong
X.XInternAtom.restype = ctypes.c_ulong
d = X.XOpenDisplay(disp.encode())
if not d: sys.exit(f"cannot open display {disp}")
d = ctypes.c_void_p(d)

class ClientMessage(ctypes.Structure):
    _fields_ = [("type", ctypes.c_int), ("serial", ctypes.c_ulong), ("send_event", ctypes.c_int), ("display", ctypes.c_void_p),
                ("window", ctypes.c_ulong), ("message_type", ctypes.c_ulong), ("format", ctypes.c_int), ("data", ctypes.c_long * 5)]
class XEvent(ctypes.Union):
    _fields_ = [("xclient", ClientMessage), ("pad", ctypes.c_long * 24)]

def children(w):
    root, parent, kids, n = ctypes.c_ulong(), ctypes.c_ulong(), ctypes.POINTER(ctypes.c_ulong)(), ctypes.c_uint()
    if not X.XQueryTree(d, ctypes.c_ulong(w), ctypes.byref(root), ctypes.byref(parent), ctypes.byref(kids), ctypes.byref(n)): return []
    out = [kids[i] for i in range(n.value)]
    if n.value: X.XFree(kids)
    return out

def title(w):
    p = ctypes.c_char_p()
    if X.XFetchName(d, ctypes.c_ulong(w), ctypes.byref(p)) and p.value is not None:
        t = p.value; return t
    return b""

protocols = X.XInternAtom(d, b"WM_PROTOCOLS", 0); delete = X.XInternAtom(d, b"WM_DELETE_WINDOW", 0)
hits = []
stack = [X.XDefaultRootWindow(d)]
while stack:
    w = stack.pop(); t = title(w)
    if listing:
        if t: print(f"0x{w:x} {t.decode(errors='replace')}")
        stack.extend(children(w)); continue
    if name and name in t: hits.append((w, t))
    else: stack.extend(children(w))
for w, t in hits:
    ev = XEvent(); ev.xclient.type = 33; ev.xclient.window = w; ev.xclient.message_type = protocols; ev.xclient.format = 32
    ev.xclient.data[0] = delete; ev.xclient.data[1] = 0
    X.XSendEvent(d, ctypes.c_ulong(w), 0, 0, ctypes.byref(ev))
    print(f"asked to close: 0x{w:x} {t.decode(errors='replace')}")
X.XFlush(d)
sys.exit(0 if hits or listing else 1)

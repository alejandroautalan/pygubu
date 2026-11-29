from tkinter import ttk

from .tkscrolledframe import ScrolledFrameBase


class ScrolledFrame(ScrolledFrameBase, ttk.Frame):
    _framecls = ttk.Frame
    _sbarcls = ttk.Scrollbar

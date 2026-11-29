from tkinter import ttk

from pygubu.widgets.tkscrollbarhelper import ScrollbarHelperBase


class TTKScrollbarHelperFactory(type):
    def __new__(mcs, clsname, superclasses, attrs):
        return type.__new__(mcs, str(clsname), superclasses, attrs)


ScrollbarHelper = TTKScrollbarHelperFactory(
    "ScrollbarHelper",
    (ScrollbarHelperBase, ttk.Frame, object),
    {"_framecls": ttk.Frame, "_sbarcls": ttk.Scrollbar},
)

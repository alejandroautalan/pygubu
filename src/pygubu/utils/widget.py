"""Widget utility functions."""

import tkinter as tk


def crop_widget(widget, *, recursive=False):
    """Remove standard widget functionality."""

    # Remove standard bindings
    wclass = widget.winfo_class()
    bindtags = widget.bindtags()
    if wclass in bindtags:
        bindtags = list(bindtags)
        bindtags.remove(wclass)
        widget.bindtags(bindtags)
    # Don't take focus
    try:
        widget.configure(takefocus=False)
    except Exception:  # pylint:disable=broad-exception-caught
        pass

    if recursive:
        for childw in widget.winfo_children():
            crop_widget(childw, recursive=recursive)


def iter_parents(widget: tk.Widget):
    top = str(widget.winfo_toplevel())
    parent = widget.winfo_parent()
    if not parent or parent == "." or isinstance(widget, tk.Menu):
        return
    while top != parent:
        pw = widget.nametowidget(parent)
        yield pw
        parent = pw.winfo_parent()


def iter_to_toplevel(widget: tk.Widget):
    """Iter parents of widget including widget itself"""
    yield widget
    yield from iter_parents(widget)


class HideableMixin:  # pylint:disable=too-few-public-methods
    """Allows to hide a tk.Widget."""

    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self._is_hidden = None
        self._layout = None
        self._layout_info = None

    @property
    def hidden(self):
        return self._is_hidden

    @hidden.setter
    def hidden(self, state: bool):
        if state:
            self._hide()
        else:
            self._show()

    def _hide(self):
        if self._is_hidden is None:
            self._layout = m = self.winfo_manager()
            if m == "pack":
                self._layout_info = self.pack_info()
                self._layout_info.pop("in", None)
                parent = self.nametowidget(self.winfo_parent())
                wlist = parent.pack_slaves()
                total = len(wlist)
                self_index = wlist.index(self)
                if total > 1:
                    if self_index == 0:
                        self._layout_info["before"] = wlist[1]
                    else:
                        self._layout_info["after"] = wlist[self_index - 1]

            elif m == "place":
                self._layout_info = info = self.place_info()
                info.pop("in", None)
                # NOTE: ttkbootstrap issue with localization ??
                for key in ("relx", "rely", "relwidth", "relheight"):
                    info[key] = str(info[key]).replace(",", ".")
            self._is_hidden = False

        if self._is_hidden is False:
            if self._layout == "pack":
                self.pack_forget()
            elif self._layout == "grid":
                self.grid_remove()
            elif self._layout == "place":
                self.place_forget()
            self._is_hidden = True

    def _show(self):
        if self._is_hidden:
            layout = self._layout
            if layout == "pack":
                self.pack(**self._layout_info)
            elif layout == "grid":
                self.grid()
            elif layout == "place":
                self.place(**self._layout_info)
            self._is_hidden = False


class WidgetConfigureMixin:
    """Class Mixin to make easy adding properties a la tkinter way.

    Tkinter widget option management as used in class tk.Misc:
        cget(option) to get a widget option.
        configure(option=value) to set widget option
        configure(option) to get info about option

    Usage example: Manage a new "help" property

        class EntryWithHelp(WidgetConfigureMixin, ttk.Entry)
            PROP_HELP = "help"

            def __init__(self, args, **kw):
                self._help = ""
                super().__init__(args, **kw)

            def _widget_cget(self, option):
                if option == self.PROP_HELP:
                    return self._help
                return super()._widget_cget(option)

            def _configure_set(self, **kw):
                if self.PROP_HELP in kw:
                    self._help = kw.pop(self.PROP_HELP)
                return super()._configure_set(**kw)

            def _configure_get(self, option):
                ip option == self.PROP_HELP:
                    # Option information:
                    # (argvName, dbName, dbClass, defValue, current value)
                    return (self.PROP_HELP, None, None, "", self._help)
                return super()._configure_get(option)

    """

    def _configure_get(self, option):
        """Return option information"""
        return super().configure(option)

    def _configure_set(self, **kw):
        """Sets widgets options"""
        return super().configure(**kw)

    def _widget_cget(self, option):
        """Get widget option"""
        return super().cget(option)

    def cget(self, key):
        return self._widget_cget(key)

    def configure(self, cnf=None, **kwargs):
        if cnf is not None:
            return self._configure_get(cnf)
        return self._configure_set(**kwargs)

    def __getitem__(self, key: str):
        return self._widget_cget(key)

    def __setitem__(self, key: str, value):
        self._configure_set(**{key: value})

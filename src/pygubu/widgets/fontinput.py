#!/usr/bin/python3
import sys
import tkinter as tk
from contextlib import suppress
from tkinter import font, ttk

import pygubu.widgets.fontinputui as baseui
from pygubu.component.style_manager import IStyleDefinition
from pygubu.utils.font import tkfontstr_to_dict
from pygubu.utils.widget import WidgetConfigureMixin

PREDEFINED_FONTS = [
    "TkDefaultFont",
    "TkTextFont",
    "TkFixedFont",
    "TkMenuFont",
    "TkHeadingFont",
    "TkCaptionFont",
    "TkSmallCaptionFont",
    "TkIconFont",
    "TkTooltipFont",
]

PLATFORM = sys.platform
if PLATFORM in ("win32", "cygwin"):
    PREDEFINED_FONTS.extend(
        ("system", "ansi", "device", "systemfixed", "ansifixed", "oemfixed")
    )
if PLATFORM == "darwin":
    PREDEFINED_FONTS.extend(
        (
            "system",
            "application",
            "menu",
            "systemSystemFont",
            "systemEmphasizedSystemFont",
            "systemSmallSystemFont",
            "systemSmallEmphasizedSystemFont",
            "systemApplicationFont",
            "systemLabelFont",
            "systemViewsFont",
            "systemMenuTitleFont",
            "systemMenuItemFont",
            "systemMenuItemMarkFont",
            "systemMenuItemCmdKeyFont",
            "systemWindowTitleFont",
            "systemPushButtonFont",
            "systemUtilityWindowTitleFont",
            "systemAlertHeaderFont",
            "systemToolbarFont",
            "systemMiniSystemFont",
            "systemDetailSystemFont",
            "systemDetailEmphasizedSystemFont",
        )
    )


class Icon:  # pylint:disable=too-few-public-methods
    WEIGHT: str = "weight"
    SLANT: str = "slant"
    UNDERLINE: str = "underline"
    OVERSTRIKE: str = "overstrike"
    _KDATA_PNG = 1
    _KDATA_GIF = 2
    _KIMG = 3
    _META = {
        WEIGHT: {
            _KDATA_PNG: (
                b"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAACXBIWXMAAA3XAAAN1wFC"
                b"KJt4AAAApElEQVQ4y83SMQ5BQRSF4Q8lhVIUWpFoLMACWAClvehtwibUCo1EdKLQSHSU"
                b"JF5EnmYkIooxDSeZTM7M5L9zTy6/VuHDWRe1F3/HFptY6A35hzVFMQaQY/DiS+jhitH7"
                b"4xjiHTPMQ3tfA6CKNvYxIeZYYxd8B3VkaOIY84PsrYUDypikhPhUP9y1UjKARdgbKYAK"
                b"xrhglTpIZwxTRlmovMTJ3+kBfHQpHDGWZagAAAAASUVORK5CYII="
            ),
            _KDATA_GIF: (
                b"R0lGODlhEAAQAIABAAAAAP///yH5BAEKAAEALAAAAAAQABAAAAIfjI+py70AI2gT1Zcg"
                b"u4ZnqW1gqHiB2ZXbJ4LOC8dLAQA7"
            ),
        },
        SLANT: {
            _KDATA_PNG: (
                b"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAACXBIWXMAAA3XAAAN1wFC"
                b"KJt4AAAAj0lEQVQ4y83SMQ4BURCH8Z8tcASNiMYdFCoaLsLxREGlcgeFZqPTU5AtaKYQ"
                b"id31FEwymeJNvvle8ufX1Sh5a2MWs48DTtjVhQ9R4P7UeYrlCsvULzZxxjwVMAn13ruF"
                b"rAIwxR7HbwCbVP1u6I9TAQtc0Cpbyir0t7h9ejl/CU8Roaod5RE6GATsinXMP6wH1K8d"
                b"DvLj3yoAAAAASUVORK5CYII="
            ),
            _KDATA_GIF: (
                b"R0lGODlhEAAQAIABAAAAAP///yH5BAEKAAEALAAAAAAQABAAAAIajI+py+0AoTNyUnsA"
                b"DtX2qW2hNzbRt6WqUgAAOw=="
            ),
        },
        UNDERLINE: {
            _KDATA_PNG: (
                b"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAACXBIWXMAAA3XAAAN1wFC"
                b"KJt4AAAAl0lEQVQ4y83TMQrCQBCF4S9RIZfRUrGyt5JcRy+lgq2Nd9B72AhBtJkikY0J"
                b"CJIHU+z/lsfs7ixD1BJFghfhdapCmeBleA3liY3jqF48//W8qYBnCx+F1xlwwzTBZ7j2"
                b"6WqHO+Y1tgi27RMwwTFu/BJV4RBeQ1lLSIYNVrE+Y/+XCazw6qiqPpHZx6iu47m+6YkT"
                b"HsP4eW9nXx7XH08P8gAAAABJRU5ErkJggg=="
            ),
            _KDATA_GIF: (
                b"R0lGODlhEAAQAIABAAAAAP///yH5BAEKAAEALAAAAAAQABAAAAIdjI+py72g4ItMIpuw"
                b"0Qdg33yOR3KR6YTlmrbuGxQAOw=="
            ),
        },
        OVERSTRIKE: {
            _KDATA_PNG: (
                b"iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAACXBIWXMAAA3XAAAN1wFC"
                b"KJt4AAAAyUlEQVQ4y83Sv0rCYRTG8Y8aKC3SHiSCQ0GBY0OjEXQPgpfR4Cx4DQ1BV9AQ"
                b"BN1GhEsRPxC3oKZ+g3+WM8QPlVcXfeCFF855vzznOS+7VmVN7QxXaGGK71RoGY+YF84T"
                b"aimAHv5wEw6ruEaGyxTAPV42sVtUhnPUUwAH/+4NDHCII0wiuBl+8YE8Ar3D1yoHOV7x"
                b"GY/LaKITeWylOsbop2SwTD94w0lK8xDPOI01VnAbo3VTABcxf/EjPSxzXFqznTaOo+cd"
                b"I3upBXtuKCA7o2yvAAAAAElFTkSuQmCC"
            ),
            _KDATA_GIF: (
                b"R0lGODlhEAAQAIABAAAAAP///yH5BAEKAAEALAAAAAAQABAAAAIdjI+py80AowOIPusO"
                b"nrFD5XmZsWXfcpJcN7auWwAAOw=="
            ),
        },
    }

    @classmethod
    def load(cls, icon_id, master=None):
        icon = None
        if icon_id in cls._META:
            icon = cls._META[icon_id].get(cls._KIMG, None)
            if icon is None:
                data_key = cls._KDATA_GIF
                if tk.TkVersion >= 8.6:
                    data_key = cls._KDATA_PNG
                icon = tk.PhotoImage(data=cls._META[icon_id][data_key], master=master)
                cls._META[icon_id][cls._KIMG] = icon
        return icon


class FontInputStyleManager(IStyleDefinition):
    UID = "FontInput"

    def setup(self, style: ttk.Style) -> None:
        buttons = (Icon.WEIGHT, Icon.SLANT, Icon.UNDERLINE, Icon.OVERSTRIKE)
        for bname in buttons:
            style_name = f"{bname}.{self.UID}.Toolbutton"
            icon = Icon.load(bname)
            style.configure(style_name, image=icon)


class FontInput(WidgetConfigureMixin, baseui.FontInputUI):
    EVENT_FONT_CHANGED = "<<FontInput:FontChanged>>"
    KEY_PRESS_MS = 850
    FONT_SIZE_DEFAULT = None
    SM = FontInputStyleManager()

    def __init__(self, master=None, variable: tk.Variable = None, **kw):
        super().__init__(master, **kw)
        tkvar = tk.StringVar(self, "") if variable is None else variable
        self._font_var = tkvar  # The current font value
        self._kp_cb = None
        self._fp_cb = None
        self._init_font_size()
        self._populate_options()
        self.SM.initialize(self)

    @classmethod
    def _init_font_size(cls):
        if cls.FONT_SIZE_DEFAULT is None:
            default_font: font.Font = font.nametofont("TkDefaultFont")
            size = default_font.cget("size")
            cls.FONT_SIZE_DEFAULT = abs(size)

    def _widget_cget(self, option):
        if option == "value":
            return self._font_var.get()
        if option == "variable":
            return self._font_var
        return super()._widget_cget(option)

    def _configure_get(self, option):
        if option in ("value", "variable"):
            return self._widget_cget(option)
        return super()._configure_get(option)

    def _configure_set(self, **kw):
        key = "variable"
        if key in kw:
            self._font_var = kw.pop(key)
            self._convert_to_form()
        key = "value"
        if key in kw:
            value = kw.pop(key)
            self._font_var.set(value)
            self._convert_to_form()
        key = "state"
        if key in kw:
            new_state = kw.pop(key)
            if new_state in ("normal", "disabled"):
                self.wfamily.configure(state=new_state)
                self.wsize.configure(state=new_state)
                self.wweight.configure(state=new_state)
                self.wslant.configure(state=new_state)
                self.wunderline.configure(state=new_state)
                self.woverstrike.configure(state=new_state)
        return super()._configure_set(**kw)

    def _populate_options(self):
        sizes = (
            5,
            6,
            8,
            9,
            10,
            11,
            12,
            14,
            16,
            18,
            20,
            24,
            30,
            36,
            42,
            48,
            60,
            72,
            84,
            96,
            120,
        )
        self.wsize.configure(values=sizes)

        families = sorted(font.families())
        values = [""] + PREDEFINED_FONTS + families
        self.wfamily.configure(values=values)

    def _convert_to_form(self):
        if self._fp_cb is None:
            self._fp_cb = self.after_idle(self._convert_to_form_after)

    def _convert_to_form_after(self):
        self._form_clear()
        fdesc = tkfontstr_to_dict(self._font_var.get())
        key = "family"
        if fdesc[key]:
            self.family_var.set(fdesc[key])
        key = "size"
        if fdesc[key]:
            self.size_var.set(fdesc[key])
        modifiers: dict = fdesc.get("modifiers", {})
        if "bold" in modifiers:
            self.w_var.set(True)
        if "italic" in modifiers:
            self.s_var.set(True)
        if "underline" in modifiers:
            self.u_var.set(True)
        if "overstrike" in modifiers:
            self.o_var.set(True)
        self._form_process()

    def _value_from_form(self) -> str:
        """Process form inputs and return a tkfont description"""
        family = self.family_var.get()
        size = self.size_var.get()
        weight = self.w_var.get()
        slant = self.s_var.get()
        underline = self.u_var.get()
        overstrike = self.o_var.get()
        modifiers = []
        if weight:
            modifiers.append("bold")
        if slant:
            modifiers.append("italic")
        if underline:
            modifiers.append("underline")
        if overstrike:
            modifiers.append("overstrike")
        modifiers_str = " ".join(modifiers)
        font_tpl = "{{{family}}} {size} {{{modifiers}}}"
        return font_tpl.format(family=family, size=size, modifiers=modifiers_str)

    def _form_clear(self):
        self.family_var.set("")
        self.size_var.set("")
        self.w_var.set(False)
        self.s_var.set(False)
        self.u_var.set(False)
        self.o_var.set(False)

    def _form_process(self):
        """Process form inputs and generate the new tkfont description.
        If the value changed from original generate event."""

        family: str = self.family_var.get()
        family = family.strip()
        new_value = None
        curr_value = self._font_var.get()

        if family == "":
            # clear options
            self._form_clear()
            new_value = ""
        else:
            size = self.size_var.get()
            if size == "":
                self.size_var.set(self.FONT_SIZE_DEFAULT)
            new_value = self._value_from_form()
        if curr_value != new_value:
            self._font_var.set(new_value)
            self.event_generate(self.EVENT_FONT_CHANGED)
            # print(new_value)
        self._fp_cb = None

    def on_keypress_after(self):
        self.call_process_form()

    def on_keypress(self, event=None):
        if self._kp_cb is not None:
            self.after_cancel(self._kp_cb)
        self._kp_cb = self.after(self.KEY_PRESS_MS, self.on_keypress_after)

    def on_validate_size(self, p_entry_value):
        """Allow only numbers above 0"""

        valid = False

        if p_entry_value == "":
            valid = True
        else:
            with suppress(ValueError):
                value = int(p_entry_value)
                valid = value > 0

        return valid

    def call_process_form(self, event=None):
        if self._fp_cb is None:
            self._fp_cb = self.after_idle(self._form_process)

    def on_modifier_clicked(self):
        self._form_process()


if __name__ == "__main__":
    root = tk.Tk()
    widget = FontInput(root)
    widget.configure(
        value="{Helvetica} 12 {bold}",
        # state="disabled"
    )
    widget.pack(expand=True, fill="both")
    root.mainloop()

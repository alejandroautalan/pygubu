# pylint: disable=import-error,too-few-public-methods
import tkinter as tk

import customtkinter as ctk
from customtkinter.windows.widgets.core_widget_classes import CTkBaseClass

from pygubu.plugins.pygubu.designer.basehelpers import (
    ToplevelPreviewBaseBO,
    ToplevelPreviewFactory,
    ToplevelPreviewMixin,
)

from ..tabview import CTkTabviewBO
from ..widgets import CTkFrameBO, CTkSegmentedButtonBO


#
# Preview class for CTkFrame
#
class CTkFrameForPreview(ctk.CTkFrame):
    def winfo_children(self):
        # CTkFrame has a hidden canvas inside. So, to make it clickable on preview
        # we need a hack.
        # pylint: disable=bad-super-call
        return super(tk.Frame, self).winfo_children()  # noqa: PLE003


class CTkFramePreviewBO(CTkFrameBO):
    class_ = CTkFrameForPreview


#
# Preview class for Tabview
#
class CTkTabviewForPreview(ctk.CTkTabview):
    #    def winfo_children(self):
    #        return super(tk.Frame, self).winfo_children()

    def bind(self, sequence=None, func=None, add=None):
        # pylint: disable=bad-super-call
        return super(tk.Frame, self).bind(sequence, func, add)  # noqa: PLE003


class CTkTabviewForPreviewBO(CTkTabviewBO):
    class_ = CTkTabviewForPreview


#
# Preview classes for ctk.CTKSegmentedbutton:
#


class CTkSegmentedButtonForPreview(ctk.CTkSegmentedButton):
    # pylint: disable=unused-argument
    def bind(self, sequence=None, func=None, add=None):
        # FIXME: this is not working...
        #        I can't select a segmented button in preview ㅜㅜ
        for child_name in self.winfo_children():
            child = self.nametowidget(child_name)
            child.bind(sequence, func, True)


class CTkSegmentedButtonForPreviewBO(CTkSegmentedButtonBO):
    class_ = CTkSegmentedButtonForPreview


#
# Preview classes for CTKToplevel
#
class CTKToplevelPreviewMixin:
    def configure(self, cnf=None, **kw):
        if cnf:
            return super().configure(cnf, **kw)
        # configure properties not supported by CtkFrame but yes by CtkToplevel
        props = ("borderwidth", "highlightbackground", "highlightthickness")
        for pname in props:
            if pname in kw:
                # pylint: disable=bad-super-call
                super(CTkBaseClass, self).configure(**{pname: kw.pop(pname)})
        return super().configure(cnf, **kw)


CTKToplevelPreview = ToplevelPreviewFactory(
    "CTKToplevelPreview",
    (CTKToplevelPreviewMixin, ToplevelPreviewMixin, CTkFrameForPreview, object),
    {},
)


class CTkToplevelPreviewBO(ToplevelPreviewBaseBO):
    class_ = CTKToplevelPreview
    ro_properties = ToplevelPreviewBaseBO.ro_properties + (
        "background",
        "fg_color",
    )

    def _process_property_value(self, pname, value):
        if pname in ("width", "height"):
            return int(value)
        return super()._process_property_value(pname, value)


#
# Preview classes for CTK
#
class CTKPreviewMixin:
    def configure(self, cnf=None, **kw):
        if cnf:
            return super().configure(cnf, **kw)
        # configure properties not supported by CtkFrame but yes by Ctk
        props = ("padx", "pady", "relief", "takefocus")
        for pname in props:
            if pname in kw:
                # pylint: disable=bad-super-call
                super(CTkBaseClass, self).configure(**{pname: kw.pop(pname)})
        return super().configure(cnf, **kw)


CTKPreview = ToplevelPreviewFactory(
    "CTKPreview",
    (CTKPreviewMixin, ToplevelPreviewMixin, CTkFrameForPreview, object),
    {},
)


class CTkPreviewBO(CTkToplevelPreviewBO):
    class_ = CTKPreview
    properties = ToplevelPreviewBaseBO.properties + ("appearance_mode",)
    ro_properties = ToplevelPreviewBaseBO.ro_properties + ("fg_color",)

    def _set_property(self, target_widget, pname, value):
        if pname == "appearance_mode":
            ctk.set_appearance_mode(value)
        elif pname == "color_theme":
            ctk.set_default_color_theme(value)
        else:
            super()._set_property(target_widget, pname, value)

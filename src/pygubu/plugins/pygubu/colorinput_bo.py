#!/usr/bin/python3
from pygubu.api.v1 import (
    BuilderObject,
    register_widget,
)
from pygubu.widgets.colorinput import ColorInput

from ._config import GINPUT, _section_widgets, nspygubu

#
# Builder definition section
#


class ColorInputBO(BuilderObject):
    class_ = ColorInput
    virtual_events = (ColorInput.EVENT_COLOR_CHANGED,)
    properties = ("value", "textvariable")


register_widget(
    nspygubu.widgets.ColorInput,
    ColorInputBO,
    "ColorInput",
    _section_widgets,
    group=GINPUT,
)

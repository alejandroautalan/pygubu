#!/usr/bin/python3
from pygubu.api.v1 import (
    BuilderObject,
    register_widget,
)
from pygubu.widgets.fontinput import FontInput

from ._config import GINPUT, _section_widgets, nspygubu

#
# Builder definition section
#


class FontInputBO(BuilderObject):
    class_ = FontInput
    virtual_events = (FontInput.EVENT_FONT_CHANGED,)


register_widget(
    nspygubu.widgets.FontInput,
    FontInputBO,
    "FontInput",
    _section_widgets,
    group=GINPUT,
)

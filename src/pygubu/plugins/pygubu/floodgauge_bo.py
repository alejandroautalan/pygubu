#!/usr/bin/python3
from pygubu.api.v1 import register_widget
from pygubu.plugins.ttk.ttkstdwidgets import TTKProgressbar
from pygubu.widgets.floodgauge import Floodgauge

from ._config import GINPUT, _section_widgets, nspygubu

#
# Builder definition section
#


class FloodgaugeBO(TTKProgressbar):
    class_ = Floodgauge
    properties = TTKProgressbar.properties + ("mask", "text", "textvariable")


register_widget(
    nspygubu.widgets.Floodgauge,
    FloodgaugeBO,
    "Floodgauge",
    _section_widgets,
    group=GINPUT,
)

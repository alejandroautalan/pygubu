import pygubu.plugins.pygubu.colorinput_bo as cib
import pygubu.plugins.pygubu.combobox_bo as cbb
import pygubu.plugins.pygubu.fontinputbo as fib
from pygubu.api.v1 import register_widget
from pygubu.forms import pygubuwidget
from pygubu.plugins.pygubu._config import (
    GINPUT,
    _section_forms,
    nspygubu,
)

from .base import WidgetBOMixin


class PygubuComboboxBO(WidgetBOMixin, cbb.ComboboxBO):
    class_ = pygubuwidget.PygubuCombobox
    properties = cbb.ComboboxBuilder.properties + WidgetBOMixin.base_properties
    ro_properties = cbb.ComboboxBuilder.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.pygubuwidget.PygubuCombobox,
    PygubuComboboxBO,
    "PygubuCombobox",
    _section_forms,
    group=GINPUT,
)


class FontInputFWBO(WidgetBOMixin, fib.FontInputBO):
    class_ = pygubuwidget.FontInputFW
    properties = fib.FontInputBO.properties + WidgetBOMixin.base_properties
    ro_properties = fib.FontInputBO.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.pygubuwidget.FontInput,
    FontInputFWBO,
    "FontInput",
    _section_forms,
    group=GINPUT,
)


class ColorInputFWBO(WidgetBOMixin, cib.ColorInputBO):
    class_ = pygubuwidget.ColorInputFW
    properties = cib.ColorInputBO.properties + WidgetBOMixin.base_properties
    ro_properties = cib.ColorInputBO.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.pygubuwidget.ColorInput,
    ColorInputFWBO,
    "ColorInput",
    _section_forms,
    group=GINPUT,
)

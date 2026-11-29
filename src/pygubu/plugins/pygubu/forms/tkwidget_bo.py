import pygubu.plugins.tk.tkstdwidgets as tkw
from pygubu.api.v1 import register_widget
from pygubu.forms import tkwidget
from pygubu.plugins.pygubu._config import (
    GINPUT,
    _section_forms,
    nspygubu,
)
from pygubu.plugins.pygubu.tkscrollbarhelper_bo import TKSBHelperBO

from .base import WidgetBOMixin


class TextBO(WidgetBOMixin, tkw.TKText):
    class_ = tkwidget.Text
    properties = tkw.TKText.properties + WidgetBOMixin.base_properties
    ro_properties = tkw.TKText.ro_properties + WidgetBOMixin.base_properties


_tk_text_builder_uid = nspygubu.forms.tkwidget.Text

register_widget(
    _tk_text_builder_uid,
    TextBO,
    "Text",
    _section_forms,
    group=GINPUT,
)


TKSBHelperBO.add_allowed_child(_tk_text_builder_uid)

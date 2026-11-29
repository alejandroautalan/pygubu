import pygubu.plugins.ttk.ttkstdwidgets as ttkw
from pygubu.api.v1 import register_widget
from pygubu.forms import ttkwidget
from pygubu.plugins.pygubu._config import (
    GCONTAINER,
    GDISPLAY,
    GINPUT,
    _section_forms,
    nspygubu,
)
from pygubu.plugins.pygubu.scrollbarhelper_bo import TTKSBHelperBO

from .base import WidgetBOMixin
from .tkwidget_bo import _tk_text_builder_uid

# Register text as child of TTKSBHelperBO
TTKSBHelperBO.add_allowed_child(_tk_text_builder_uid)


class FrameFormBuilderBO(WidgetBOMixin, ttkw.TTKFrame):
    class_ = ttkwidget.FrameFormBuilder
    properties = ttkw.TTKFrame.properties + WidgetBOMixin.base_properties
    ro_properties = ttkw.TTKFrame.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.ttkwidget.FrameFormBuilder,
    FrameFormBuilderBO,
    "FrameFormBuilder",
    _section_forms,
    group=GCONTAINER,
)


class EntryBO(WidgetBOMixin, ttkw.TTKEntry):
    class_ = ttkwidget.Entry
    properties = ttkw.TTKEntry.properties + WidgetBOMixin.base_properties
    ro_properties = ttkw.TTKEntry.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.ttkwidget.Entry,
    EntryBO,
    "Entry",
    _section_forms,
    group=GINPUT,
)


class LabelWidgetInfoBO(WidgetBOMixin, ttkw.TTKLabel):
    class_ = ttkwidget.LabelWidgetInfo
    properties = ttkw.TTKLabel.properties + WidgetBOMixin.base_properties
    ro_properties = ttkw.TTKLabel.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.ttkwidget.LabelWidgetInfo,
    LabelWidgetInfoBO,
    "LabelWidgetInfo",
    _section_forms,
    group=GDISPLAY,
)


class LabelBO(WidgetBOMixin, ttkw.TTKLabel):
    class_ = ttkwidget.Label
    properties = ttkw.TTKLabel.properties + WidgetBOMixin.base_properties
    ro_properties = ttkw.TTKLabel.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.ttkwidget.Label,
    LabelBO,
    "Label",
    _section_forms,
    group=GDISPLAY,
)


class CheckbuttonBO(WidgetBOMixin, ttkw.TTKCheckbutton):
    class_ = ttkwidget.Checkbutton
    properties = ttkw.TTKCheckbutton.properties + WidgetBOMixin.base_properties
    ro_properties = ttkw.TTKCheckbutton.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.ttkwidget.Checkbutton,
    CheckbuttonBO,
    "Checkbutton",
    _section_forms,
    group=GINPUT,
)


class ComboboxBO(WidgetBOMixin, ttkw.TTKCombobox):
    class_ = ttkwidget.Combobox
    properties = ttkw.TTKCombobox.properties + WidgetBOMixin.base_properties
    ro_properties = ttkw.TTKCombobox.ro_properties + WidgetBOMixin.base_properties


register_widget(
    nspygubu.forms.ttkwidget.Combobox,
    ComboboxBO,
    "Combobox",
    _section_forms,
    group=GINPUT,
)

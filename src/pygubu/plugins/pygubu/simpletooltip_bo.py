from pygubu.api.v1 import (
    BuilderObject,
    register_widget,
)
from pygubu.component.builderobject import FamilyType
from pygubu.widgets.simpletooltip import Tooltip, Tooltipttk

from ._config import GDISPLAY, _section_widgets, nspygubu


class TooltipBaseBO(BuilderObject):
    allow_bindings = False
    layout_required = False
    family = FamilyType.MODIFIER

    def realize(self, parent, extra_init_args: dict = None):
        self.widget = parent.get_child_master()
        if self.class_ is not None:
            self.widget.simple_tooltip = self.class_(self.widget)
        return self.widget

    def _set_property(self, target_widget, pname, value):
        target_widget.simple_tooltip.label_options[pname] = value


class SimpleTooltipBO(TooltipBaseBO):
    class_ = Tooltip
    properties = (
        "text",
        "font",
        "background",
        "foreground",
        "justify",
        "wraplength",
        "relief",
        "borderwidth",
        "padx",
        "pady",
    )


register_widget(
    nspygubu.widgets.Tooltip,
    SimpleTooltipBO,
    "Tooltip",
    _section_widgets,
    group=GDISPLAY,
)


class SimpleTooltipttkBO(SimpleTooltipBO):
    class_ = Tooltipttk
    properties = (
        "text",
        "font",
        "foreground",
        "background",
        "justify",
        "wraplength",
        "relief",
        "borderwidth",
        "style",
    )


register_widget(
    nspygubu.widgets.Tooltipttk,
    SimpleTooltipttkBO,
    "Tooltipttk",
    _section_widgets,
    group=GDISPLAY,
)

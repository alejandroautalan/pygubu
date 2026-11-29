from pygubu.api.v1 import register_widget
from pygubu.plugins.ttk.ttkstdwidgets import (
    TTKTreeviewBO,
    TTKTreeviewColumnBO,
)
from pygubu.widgets.filterabletreeview import FilterableTreeview

from ._config import GDISPLAY, _section_widgets, nspygubu
from .scrollbarhelper_bo import TTKSBHelperBO


class FilterableTreeviewBO(TTKTreeviewBO):
    class_ = FilterableTreeview
    # virtual_events = TTKTreeviewBO.virtual_events + (
    #     "<<FilterableTreeview:NoResults>>",
    # )


_builder_uid = nspygubu.widgets.FilterableTreeview
if _builder_uid not in TTKTreeviewColumnBO.allowed_parents:
    TTKTreeviewColumnBO.add_allowed_parent(_builder_uid)
if _builder_uid not in TTKSBHelperBO.allowed_children:
    TTKSBHelperBO.add_allowed_child(_builder_uid)

register_widget(
    _builder_uid,
    FilterableTreeviewBO,
    "FilterableTreeview",
    _section_widgets,
    group=GDISPLAY,
)

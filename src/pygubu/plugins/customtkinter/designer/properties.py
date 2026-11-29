# pylint: disable=import-error,invalid-name
import customtkinter as ctk

from pygubu.api.v1 import register_custom_property
from pygubu.i18n import _

from .._config import namespace, nsctk

_builder_all = f"{namespace}.*"

_maxsize_help = _("Set the maximum window size.")
_minsize_help = _("Set the minimum window size.")
_tabview_tab_label_help = _(
    "The 'name' argument of method: CTkTabview.add(self, name: str)"
)
_ctk_values_help = _(
    "Specifies the list of values to display. "
    "In code you can pass any iterable. "
    'In Designer, a json like list: ["item1", "item2"]'
)
_ctk_bg_color_help = _("Color behind the widget if it has rounded corners.")
_ctk_fg_color_help = _("Main color of the widget.")

int_editor = {"editor": "naturalnumber"}
boolean_editor = {
    "editor": "choice",
    "values": ("", "True", "False"),
    "state": "readonly",
}
font_editor = {"editor": "fontentry"}
color_editor = {"editor": "colorentry"}

plugin_properties = {
    # BEGIN INT
    # "pname": {"buid": _builder_all, "editor": "naturalnumber"},
    "border_width": {"buid": _builder_all, **int_editor},
    "border_spacing": {"buid": _builder_all, **int_editor},
    "button_corner_radius": {"buid": _builder_all, **int_editor},
    "button_length": {"buid": _builder_all, **int_editor},
    "corner_radius": {"buid": _builder_all, **int_editor},
    "height": {"buid": _builder_all, **int_editor},
    "from_": {"buid": _builder_all, **int_editor},
    "to": {"buid": _builder_all, **int_editor},
    "number_of_steps": {"buid": _builder_all, **int_editor},
    "width": {"buid": _builder_all, **int_editor},
    "checkbox_width": {"buid": _builder_all, **int_editor},
    "checkbox_height": {"buid": _builder_all, **int_editor},
    "radiobutton_width": {"buid": _builder_all, **int_editor},
    "radiobutton_height": {"buid": _builder_all, **int_editor},
    "border_width_unchecked": {"buid": _builder_all, **int_editor},
    "border_width_checked": {"buid": _builder_all, **int_editor},
    "switch_width": {"buid": _builder_all, **int_editor},
    "switch_height": {"buid": _builder_all, **int_editor},
    "minimum_pixel_length": {"buid": _builder_all, **int_editor},
    "determinate_speed": {"buid": _builder_all, "editor": "realnumber"},
    "indeterminate_speed": {"buid": _builder_all, "editor": "realnumber"},
    # END INT
    # BEGIN BOOL
    # "pname": {"buid": _builder_all, **boolean_editor},
    "dynamic_resizing": {"buid": _builder_all, **boolean_editor},
    "hover": {"buid": _builder_all, **boolean_editor},
    "activate_scrollbars": {"buid": _builder_all, **boolean_editor},
    "round_width_to_even_numbers": {"buid": _builder_all, **boolean_editor},
    "round_height_to_even_numbers": {"buid": _builder_all, **boolean_editor},
    # END BOOL
    # BEGIN FONT
    # "pname": {"buid": _builder_all, **font_editor},
    "font": {"buid": _builder_all, **font_editor},
    "dropdown_text_font": {"buid": _builder_all, **font_editor},
    "dropdown_font": {"buid": _builder_all, **font_editor},
    "label_font": {"buid": _builder_all, **font_editor},
    # END FONT
    # BEGIN COLOR
    # "pname": {"buid": _builder_all, **color_editor},
    "bg_color": {"buid": _builder_all, "help": _ctk_bg_color_help, **color_editor},
    "border_color": {"buid": _builder_all, **color_editor},
    "button_color": {"buid": _builder_all, **color_editor},
    "button_hover_color": {"buid": _builder_all, **color_editor},
    "checkmark_color": {"buid": _builder_all, **color_editor},
    "dropdown_color": {"buid": _builder_all, **color_editor},
    "dropdown_hover_color": {"buid": _builder_all, **color_editor},
    "dropdown_text_color": {"buid": _builder_all, **color_editor},
    "dropdown_fg_color": {"buid": _builder_all, **color_editor},
    "fg_color": {"buid": _builder_all, "help": _ctk_fg_color_help, **color_editor},
    "hover_color": {"buid": _builder_all, **color_editor},
    "placeholder_text_color": {"buid": _builder_all, **color_editor},
    "progress_color": {"buid": _builder_all, **color_editor},
    "selected_color": {"buid": _builder_all, **color_editor},
    "selected_hover_color": {"buid": _builder_all, **color_editor},
    "unselected_color": {"buid": _builder_all, **color_editor},
    "unselected_hover_color": {"buid": _builder_all, **color_editor},
    "segmented_button_fg_color": {"buid": _builder_all, **color_editor},
    "segmented_button_selected_color": {"buid": _builder_all, **color_editor},
    "segmented_button_selected_hover_color": {"buid": _builder_all, **color_editor},
    "segmented_button_unselected_color": {"buid": _builder_all, **color_editor},
    "segmented_button_unselected_hover_color": {"buid": _builder_all, **color_editor},
    "text_color": {"buid": _builder_all, **color_editor},
    "text_color_disabled": {"buid": _builder_all, **color_editor},
    "scrollbar_button_color": {"buid": _builder_all, **color_editor},
    "scrollbar_button_hover_color": {"buid": _builder_all, **color_editor},
    "scrollbar_fg_color": {"buid": _builder_all, **color_editor},
    "background_corner_colors": {"buid": _builder_all, **color_editor},
    "label_fg_color": {"buid": _builder_all, **color_editor},
    "label_text_color": {"buid": _builder_all, **color_editor},
    # END COLOR
    "appearance_mode": {
        "buid": _builder_all,
        "editor": "choice",
        "values": ("", "dark", "light"),
        "state": "readonly",
    },
    "color_theme": {
        "buid": _builder_all,
        "editor": "choice",
        "values": ("", "blue", "green", "dark-blue", "sweetkind"),
        "state": "readonly",
        "help": _("Default color theme."),
    },
    "command": [
        {"buid": _builder_all, "editor": "simplecommandentry"},
        {"buid": nsctk.CTkScrollbar, "editor": "scrollcommandentry"},
    ],
    "label": {
        "buid": [nsctk.CTkTabviewTab, nsctk.OldCTkTabview.Tab],
        "editor": "entry",
        "help": _tabview_tab_label_help,
    },
    "label_text": {"buid": _builder_all, "editor": "text"},
    "label_anchor": {
        "buid": nsctk.CTkScrollableFrame,
        "editor": "choice",
        "values": (
            "",
            "n",
            "ne",
            "nw",
            "e",
            "w",
            "s",
            "se",
            "sw",
            "center",
        ),
        "state": "readonly",
    },
    "minsize": {
        "buid": [nsctk.CTk, nsctk.CTkToplevel],
        "editor": "whentry",
        "help": _minsize_help,
    },
    "maxsize": {
        "buid": [nsctk.CTk, nsctk.CTkToplevel],
        "editor": "whentry",
        "help": _maxsize_help,
    },
    "orientation": [
        {
            "buid": _builder_all,
            "editor": "choice",
            "values": ("vertical", "horizontal"),
            "default_value": "horizontal",
            "state": "readonly",
        },
        {
            "buid": [nsctk.CTkScrollableFrame, nsctk.CTkScrollbar],
            "editor": "choice",
            "values": ("vertical", "horizontal"),
            "default_value": "vertical",
            "state": "readonly",
        },
    ],
    "placeholder_text": {"buid": _builder_all, "editor": "entry"},
    "state": [
        {
            "buid": _builder_all,
            "editor": "choice",
            "values": ("", "normal", "active", "disabled"),
            "state": "readonly",
        },
        {
            "buid": [nsctk.CTkOptionMenu, nsctk.CTkComboBox],
            "editor": "choice",
            "values": ("", "normal", "disabled", "readonly"),
            "state": "readonly",
        },
    ],
    "text": {"buid": _builder_all, "editor": "text"},
    "values": [
        {"buid": _builder_all, "editor": "entry"},
        {
            "buid": [
                nsctk.CTkOptionMenu,
                nsctk.CTkComboBox,
                nsctk.CTkSegmentedButton,
            ],
            "editor": "json_entry",
            "json_type": list,
            "help": _ctk_values_help,
        },
    ],
    "variable": [
        {"buid": _builder_all, "editor": "tkvarentry"},
        {
            "buid": [nsctk.CTkProgressBar, nsctk.CTkSlider],
            "editor": "tkvarentry",
            "type_choices": ("int", "double"),
            "type_default": "int",
        },
    ],
    "wrap": {
        "buid": nsctk.CTkTextbox,
        "editor": "choice",
        "values": ("", ctk.CHAR, ctk.WORD, ctk.NONE),
        "state": "readonly",
    },
}

for prop, prop_spec in plugin_properties.items():
    definitions = prop_spec
    if isinstance(definitions, dict):
        definitions = [definitions]
    for definition in definitions:
        builders = definition.pop("buid", _builder_all)
        if isinstance(builders, str):
            builders = [builders]
        editor = definition.pop("editor", "entry")
        for builder_uid in builders:
            register_custom_property(builder_uid, prop, editor, **definition)

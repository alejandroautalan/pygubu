# pylint: disable=invalid-name
from pygubu.api.v1 import register_custom_property
from pygubu.i18n import _
from pygubu.plugins.awesometkinter import _plugin_uid

_builder_all = f"{_plugin_uid}.*"
_button3d = f"{_plugin_uid}.Button3d"
_radiobutton = f"{_plugin_uid}.Radiobutton"
_checkbutton = f"{_plugin_uid}.Checkbutton"
_frame3d = f"{_plugin_uid}.Frame3d"
_scrollableframe = f"{_plugin_uid}.ScrollableFrame"
_autowraplabel = f"{_plugin_uid}.AutoWrappingLabel"
_autofitlabel = f"{_plugin_uid}.AutofitLabel"
_radialpbar = f"{_plugin_uid}.RadialProgressbar"
_radialpbar3d = f"{_plugin_uid}.RadialProgressbar3d"
_segmentbar = f"{_plugin_uid}.Segmentbar"
_simplesbar = f"{_plugin_uid}.SimpleScrollbar"
_scrolledtext = f"{_plugin_uid}.ScrolledText"


plugin_properties = {
    "autoscroll": [
        {
            "buid": _scrollableframe,
            "editor": "choice",
            "values": ("", "false", "true"),
            "state": "readonly",
            "help": _("auto scroll to bottom if new items added to frame"),
        },
        {
            "buid": _scrolledtext,
            "editor": "choice",
            "values": ("", "false", "true"),
            "state": "readonly",
            "help": _("automatic vertical scrolling"),
        },
    ],
    "base_img": {
        "buid": _radialpbar,
        "editor": "imageentry",
        "help": _("base image for progressbar"),
    },
    "check_mark_color": {
        "buid": _checkbutton,
        "editor": "colorentry",
    },
    "bd": {"buid": _scrolledtext, "editor": "naturalnumber", "help": _("border width")},
    "bg": [
        {"buid": _button3d, "editor": "colorentry", "help": _("button color")},
        {
            "buid": _radiobutton,
            "editor": "colorentry",
            "help": _('background color "should match parent bg"'),
        },
        {"buid": _frame3d, "editor": "colorentry", "help": _("color of frame")},
        {
            "buid": _scrollableframe,
            "editor": "colorentry",
            "help": _("background color"),
        },
        {"buid": _radialpbar, "editor": "colorentry", "help": _("color of base ring")},
        {"buid": [_segmentbar, _simplesbar], "editor": "colorentry"},
        {"buid": _scrolledtext, "editor": "colorentry", "help": _("background color")},
    ],
    "box_color": {
        "buid": _checkbutton,
        "editor": "colorentry",
    },
    "fg": [
        {
            "buid": [_button3d, _radiobutton],
            "editor": "colorentry",
            "help": _("text color"),
        },
        {
            "buid": _radialpbar,
            "editor": "colorentry",
            "help": _("color of indicator ring"),
        },
        {"buid": _radialpbar3d, "editor": "colorentry"},
        {"buid": _segmentbar, "editor": "colorentry"},
        {"buid": _scrolledtext, "editor": "colorentry", "help": _("foreground color")},
    ],
    "font": [
        {"buid": _radiobutton, "editor": "fontentry"},
        {
            "buid": _radialpbar,
            "editor": "fontentry",
            "help": _("tkinter font for percentage text"),
        },
    ],
    "font_size_ratio": {
        "buid": _radialpbar,
        "editor": "spinbox",
        "from_": 0.1,
        "to": 1,
        "increment": 0.1,
        "help": _(
            "font size to progressbar width ratio,"
            + "e.g. for a progressbar size 100 pixels, a 0.1 ratio means font size 10"
        ),
    },
    "height": [
        {"buid": _segmentbar, "editor": "dimensionentry"},
        {
            "buid": [_frame3d, _scrollableframe],
            "editor": "dimensionentry",
            "default_value": 200,
        },
    ],
    "hbar_width": [
        {
            "buid": _scrollableframe,
            "editor": "dimensionentry",
            "help": _("horizontal scrollbar width"),
        },
        {
            "buid": _scrolledtext,
            "editor": "naturalnumber",
            "help": _("horizontal scrollbar width"),
        },
    ],
    "hscroll": [
        {
            "buid": _scrollableframe,
            "editor": "choice",
            "values": ("", "false", "true"),
            "state": "readonly",
            "help": _("use horizontal scrollbar"),
        },
        {
            "buid": _scrolledtext,
            "editor": "choice",
            "values": ("", "false", "true"),
            "state": "readonly",
            "help": _("include horizontal scrollbar"),
        },
    ],
    "ind_bg": {
        "buid": _radiobutton,
        "editor": "colorentry",
        "help": _('indicator ring background "fill color"'),
    },
    "ind_mark_color": {
        "buid": _radiobutton,
        "editor": "colorentry",
        "help": _("check mark color"),
    },
    "ind_outline_color": {
        "buid": _radiobutton,
        "editor": "colorentry",
        "help": _("indicator outline / ring color"),
    },
    "indicator_img": {
        "buid": _radialpbar,
        "editor": "imageentry",
        "help": _("indicator image for progressbar"),
    },
    "max_chars": {
        "buid": _scrolledtext,
        "editor": "naturalnumber",
        "help": _(
            "maximum characters allowed in Text widget, "
            + "text will be truncated from the beginning to match the max chars"
        ),
    },
    "parent_bg": {
        "buid": _radialpbar,
        "editor": "colorentry",
        "help": _("color of parent container"),
    },
    "refresh_time": {
        "buid": _autofitlabel,
        "editor": "naturalnumber",
        "help": _("milliseconds"),
    },
    "sbar_bg": {
        "buid": [_scrollableframe, _scrolledtext],
        "editor": "colorentry",
        "help": _("color of scrollbars' trough, default to frame's background"),
    },
    "sbar_fg": {
        "buid": [_scrollableframe, _scrolledtext],
        "editor": "colorentry",
        "help": _("color of scrollbars' slider"),
    },
    "slider_color": {"buid": _simplesbar, "editor": "colorentry"},
    "text_color": {
        "buid": _checkbutton,
        "editor": "colorentry",
    },
    "text_bg": {"buid": _radialpbar3d, "editor": "colorentry"},
    "text_fg": [
        {
            "buid": _radialpbar,
            "editor": "colorentry",
            "help": _("percentage text color"),
        },
        {"buid": _radialpbar3d, "editor": "colorentry"},
    ],
    "vscroll": [
        {
            "buid": _scrollableframe,
            "editor": "choice",
            "values": ("", "false", "true"),
            "state": "readonly",
            "help": _("use vertical scrollbar"),
        },
        {
            "buid": _scrolledtext,
            "editor": "choice",
            "values": ("", "false", "true"),
            "state": "readonly",
            "help": _("include vertical scrollbar"),
        },
    ],
    "vbar_width": [
        {
            "buid": _scrollableframe,
            "editor": "dimensionentry",
            "help": _("vertical scrollbar width"),
        },
        {
            "buid": _scrolledtext,
            "editor": "naturalnumber",
            "help": _("vertical scrollbar width"),
        },
    ],
    "width": [
        {"buid": [_segmentbar, _simplesbar], "editor": "naturalnumber"},
        {
            "buid": [_frame3d, _scrollableframe],
            "editor": "dimensionentry",
            "default_value": 200,
        },
    ],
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

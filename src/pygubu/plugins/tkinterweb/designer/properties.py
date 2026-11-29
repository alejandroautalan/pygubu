# pylint:disable=invalid-name
from pygubu.api.v1 import register_custom_property
from pygubu.i18n import _
from pygubu.plugins.tkinterweb import _plugin_uid

_builder_all = f"{_plugin_uid}.*"
_htmlFrame = f"{_plugin_uid}.HtmlFrame"
_htmlLabel = f"{_plugin_uid}.HtmlLabel"
_notebook = f"{_plugin_uid}.Notebook"
_colourSelector = f"{_plugin_uid}.ColourSelector"


plugin_properties = {
    "colour": {
        "buid": _colourSelector,
        "editor": "colorentry",
        "default_value": "white",
    },
    "height": {
        "buid": _notebook,
        "editor": "dimensionentry",
        "default_value": 200,
    },
    "horizontal_scrollbar": {
        "buid": _htmlFrame,
        "editor": "choice",
        "values": ("", "true", "false", "auto"),
        "state": "readonly",
    },
    "messages_enabled": {
        "buid": _builder_all,
        "editor": "choice",
        "values": ("", "false", "true"),
        "state": "readonly",
        "help": _("Show debugging messages on console output."),
    },
    "text": {
        "buid": _htmlLabel,
        "editor": "text",
    },
    "vertical_scrollbar": {
        "buid": _htmlFrame,
        "editor": "choice",
        "values": ("", "true", "false", "auto"),
        "state": "readonly",
    },
    "width": {
        "buid": _notebook,
        "editor": "dimensionentry",
        "default_value": 200,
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

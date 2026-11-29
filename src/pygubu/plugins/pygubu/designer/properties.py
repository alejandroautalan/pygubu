import tkinter as tk

from pygubu.api.v1 import register_custom_property
from pygubu.i18n import _
from pygubu.plugins.pygubu._config import namespace, nspygubu
from pygubu.widgets.pathchooserinput import PathChooserInput

_builder_all = f"{namespace}.*"  # pylint: disable=invalid-name

_forms_all = f"{nspygubu.forms}.*"
_pathchoser_all = f"{nspygubu.widgets}.PathChooser.*"
_pathchoser_all_old = f"{nspygubu.builder_old}.pathchooser.*"

plugin_properties = {
    "calendarfg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "calendarbg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "compound": [
        {
            "buid": nspygubu.widgets.AccordionFrameGroup,
            "editor": "choice",
            "values": (
                "",
                tk.LEFT,
                tk.RIGHT,
                tk.NONE,
            ),
            "state": "readonly",
            "help": _("Icon position in the header."),
        },
        {
            "buid": nspygubu.widgets.dockwidget,
            "help": _(
                "Specifies how to display the image relative to the text, in the case"
                + " both text and image are present."
            ),
        },
    ],
    "defaultextension": {
        "buid": [_pathchoser_all, _pathchoser_all_old],
        "help": _("Dialog option. Sets default file extension."),
    },
    "expanded": {
        "buid": nspygubu.widgets.AccordionFrameGroup,
        "editor": "choice",
        "values": ("", "false", "true"),
        "state": "readonly",
        "help": _("Determine if group is shown expanded or collapsed."),
    },
    "field_name": [
        {"buid": _forms_all, "editor": "fieldname_entry"},
        {
            "buid": nspygubu.forms.ttkwidget.LabelWidgetInfo,
            "editor": "fieldname_selector",
        },
    ],
    "firstweekday": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "choice",
        "values": ("0", "6"),
        "state": "readonly",
        "default_value": "6",
    },
    "grid_anchor": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice",
        "values": (
            "nw",
            "n",
            "ne",
            "w",
            "center",
            "e",
            "sw",
            "s",
            "se",
        ),
        "state": "readonly",
        "default_value": "center",
        "help": _(
            "The anchor value controls how to place the grid within the container"
            + " window when no row/column has any weight."
        ),
    },
    "grid_dimrows": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice",
        "values": ["auto", "1", "2", "3", "4", "5", "0, 1, 0"],
        "default_value": "auto",
        "help": _("""Rows dimension specfication
Allowed values:
  Literal string "auto": automatic rows
  Integer "x": Grid has x rows
  List of comma separated weights "0, 1, 0": Grid has len(weights) rows.
  """),
    },
    "grid_dimcols": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice",
        "values": ["auto", "1", "2", "0, 1, 0"],
        "default_value": "auto",
        "help": _("""Columns dimension specfication
Allowed values:
  Literal string "auto": automatic columns
  Integer "y": Grid has y rows
  List of comma separated weights "0, 1, 0": Grid has len(weights) columns.
  """),
    },
    "grid_flow": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice_key",
        "values": [
            ("row", "Row"),
            ("column", "Column"),
        ],
        "state": "readonly",
        "default_value": "row",
        "help": _(
            "Controls the direction children are placed when flowing across the grid."
            + "\nDefault is 'row' (left-to-right, then next row). Use 'column' to fill"
            + " down first, then move to the next column."
        ),
    },
    "grid_expand": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice",
        "values": ("True", "False"),
        "state": "readonly",
        "default_value": "False",
        "help": _("Take all available space in the frame cavity."),
    },
    "grid_propagate": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice",
        "values": ("True", "False"),
        "state": "readonly",
        "default_value": "True",
        "help": _("Enable/Disable Geometry Propagation"),
    },
    "grid_chsizing": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice_key",
        "values": [
            ("fill", "Fill"),
            ("shrink_begin", "Shrink Begin"),
            ("shrink_center", "Shrink Center"),
            ("shrink_end", "Shrink End"),
        ],
        "state": "readonly",
        "default_value": "shrink_center",
        "help": _("Horizontal sizing for each grid cell."),
    },
    "grid_cvsizing": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "choice_key",
        "values": [
            ("fill", "Fill"),
            ("shrink_begin", "Shrink Begin"),
            ("shrink_center", "Shrink Center"),
            ("shrink_end", "Shrink End"),
        ],
        "state": "readonly",
        "default_value": "shrink_center",
        "help": _("Vertical sizing for each grid cell."),
    },
    "grid_gap": {
        "buid": [nspygubu.widgets.GridFrame],
        "editor": "twodimensionentry",
        "default_value": "0",
        "help": _(
            "Gap between rows and columns.\nAccepts two dimensions values,"
            + " one for rows and one for columns. If one dimension is supplied,"
            + " it applies to both.\n"
        ),
    },
    "grouped": {
        "buid": nspygubu.widgets.dockwidget,
        "editor": "choice",
        "values": ("", "true", "false"),
        "state": "readonly",
        "help": _("When True, the widget is grouped within the container panel."),
    },
    "headerbg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "headerfg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "height": [
        {
            "buid": nspygubu.widgets.AccordionFrame,
            "editor": "dimensionentry",
            "default_value": 200,
        },
        {
            "buid": nspygubu.widgets.hideableframe,
            "editor": "dimensionentry",
            "default_value": 200,
        },
        {
            "buid": nspygubu.forms.ttkwidget.FrameFormBuilder,
            "editor": "dimensionentry",
            "default_value": 200,
        },
        {
            "buid": [nspygubu.widgets.Dialog, nspygubu.builder_old.dialog],
            "editor": "dimensionentry",
            "default_value": 200,
        },
    ],
    "image": [
        {
            "buid": [_pathchoser_all, _pathchoser_all_old],
            "editor": "imageentry",
            "help": _("Image for the button."),
        },
        {
            "buid": nspygubu.widgets.dockwidget,
            "editor": "imageentry",
            "help": _("Image to use as icon."),
        },
    ],
    "img_expand": {"editor": "imageentry"},
    "img_collapse": {"editor": "imageentry"},
    "initialdir": {
        "buid": [_pathchoser_all, _pathchoser_all_old],
        "help": _("Dialog option. Sets initial directory."),
    },
    "keyvariable": {
        "buid": [
            nspygubu.widgets.Combobox,
            nspygubu.builder_old.combobox,
            nspygubu.forms.pygubuwidget.PygubuCombobox,
        ],
        "editor": "tkvarentry",
        "help": _("Tk variable associated to the key value."),
    },
    "label": {"buid": nspygubu.widgets.AccordionFrameGroup},
    "linewidth": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "choice",
        "values": ("1", "2", "3", "4"),
        "state": "readonly",
        "default_value": "1",
    },
    "mask": {"buid": nspygubu.widgets.Floodgauge},
    "markbg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "markfg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "maxsize": [
        {
            "buid": [nspygubu.widgets.Dialog, nspygubu.builder_old.dialog],
            "editor": "whentry",
        },
    ],
    "minsize": [
        {
            "buid": [nspygubu.widgets.Dialog, nspygubu.builder_old.dialog],
            "editor": "whentry",
        },
    ],
    "modal": [
        {
            "buid": [nspygubu.widgets.Dialog, nspygubu.builder_old.dialog],
            "editor": "choice",
            "values": ("true", "false"),
            "state": "readonly",
            "help": _("Determines if dialog is run in normal or modal mode."),
        },
    ],
    "month": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "choice",
        "values": (
            "",
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
            "9",
            "10",
            "11",
            "12",
        ),
        "state": "readonly",
    },
    "mustexist": {
        "buid": [_pathchoser_all, _pathchoser_all_old],
        "editor": "choice",
        "values": ("", "true", "false"),
        "state": "readonly",
        "default_value": "true",
        "help": _(
            "Dialog option. Determines if path must exist for directory and"
            + " file dialogs. The default value is True."
        ),
    },
    "pack_alignment": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "choice_key",
        "values": [
            ("begin", "Begin"),
            ("center", "Center"),
            ("end", "End"),
        ],
        "state": "readonly",
        "default_value": "begin",
        "help": _("Positioning of the pack when not expanded."),
    },
    "pack_direction": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "choice_key",
        "values": [
            ("row", "Horizontal"),
            ("column", "Vertical"),
        ],
        "state": "readonly",
        "default_value": "row",
        "help": _("Box direction or flow."),
    },
    "pack_expand": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "choice",
        "values": ("True", "False"),
        "state": "readonly",
        "default_value": "False",
        "help": _("Take all available space in the frame cavity."),
    },
    "pack_chsizing": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "choice_key",
        "values": [
            ("fill", "Fill"),
            ("shrink_begin", "Shrink Begin"),
            ("shrink_center", "Shrink Center"),
            ("shrink_end", "Shrink End"),
        ],
        "state": "readonly",
        "default_value": "shrink_center",
        "help": _("Horizontal sizing for each pack cell."),
    },
    "pack_cvsizing": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "choice_key",
        "values": [
            ("fill", "Fill"),
            ("shrink_begin", "Shrink Begin"),
            ("shrink_center", "Shrink Center"),
            ("shrink_end", "Shrink End"),
        ],
        "state": "readonly",
        "default_value": "shrink_center",
        "help": _("Vertical sizing for each pack cell."),
    },
    "pack_gap": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "dimensionentry",
        "default_value": "0",
        "help": _("Gap applied between each pack cell."),
    },
    "pack_propagate": {
        "buid": [nspygubu.widgets.PackFrame],
        "editor": "choice",
        "values": ("True", "False"),
        "state": "readonly",
        "default_value": "True",
        "help": _("Enable/Disable Geometry Propagation"),
    },
    "path": {
        "buid": [_pathchoser_all, _pathchoser_all_old],
        "help": _("Initial path value."),
    },
    "selectbg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "selectfg": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "colorentry",
    },
    "show": {
        "buid": [
            nspygubu.widgets.FilterableTreeview,
            nspygubu.widgets.EditableTreeview,
            nspygubu.builder_old.editabletreeview,
        ],
        "editor": "choice",
        "values": ("", "tree", "headings"),
        "state": "readonly",
    },
    "state": [
        {
            "buid": [
                nspygubu.widgets.CalendarView,
                nspygubu.widgets.CalendarFrame,
                nspygubu.builder_old.calendarframe,
            ],
            "editor": "choice",
            "values": ("", "normal", "disabled"),
            "state": "readonly",
        },
        {
            "buid": [nspygubu.widgets.Combobox, nspygubu.builder_old.combobox],
            "editor": "choice",
            "values": ("", "normal", "disabled"),
            "state": "readonly",
            "help": _("Combobox state."),
        },
        {
            "buid": nspygubu.forms.pygubuwidget.PygubuCombobox,
            "editor": "choice",
            "values": ("", "normal", "disabled"),
            "state": "readonly",
            "help": _("Combobox state."),
        },
        {
            "buid": [_pathchoser_all, _pathchoser_all_old],
            "editor": "choice",
            "values": ("", "normal", "disabled", "readonly"),
            "state": "readonly",
            "help": _("Path entry state."),
        },
        {
            "buid": [
                nspygubu.forms.ttkwidget.Entry,
                nspygubu.forms.ttkwidget.Combobox,
            ],
            "editor": "choice",
            "values": ("", "normal", "disabled", "readonly"),
            "state": "readonly",
        },
    ],
    "style": {
        "buid": nspygubu.widgets.AccordionFrameGroup,
        "editor": "ttkstylechoice",
        "default_value": "Toolbutton",
    },
    "text": {
        "buid": [nspygubu.widgets.Tooltip, nspygubu.widgets.Tooltipttk],
        "editor": "text",
        "help": _("Text to display in tooltip."),
    },
    "textvariable": [
        {
            "buid": [nspygubu.widgets.PathChooserButton],
            "editor": "tkvarentry",
            "help": _(
                "Tk variable whose value will be used in place of the text resource."
            ),
        },
        {
            "buid": [_pathchoser_all, _pathchoser_all_old],
            "editor": "tkvarentry",
            "help": _("Tk variable associated to the path property."),
        },
    ],
    "title": [
        {
            "buid": [_pathchoser_all, _pathchoser_all_old],
            "help": _("Dialog option. Sets dialog title."),
        },
        {
            "buid": nspygubu.widgets.dockwidget,
            "help": _("Sets the widget title."),
        },
    ],
    "type": {
        "buid": [_pathchoser_all, _pathchoser_all_old],
        "editor": "choice",
        "values": (PathChooserInput.FILE, PathChooserInput.DIR),
        "state": "readonly",
        "default_value": PathChooserInput.FILE,
        "help": _("Dialog type"),  # PathChooserInput
    },
    "value": {"buid": nspygubu.widgets.ColorInput, "editor": "colorentry"},
    "values": [
        {
            "buid": [
                nspygubu.widgets.Combobox,
                nspygubu.builder_old.combobox,
                nspygubu.forms.pygubuwidget.PygubuCombobox,
            ],
            "help": _(
                "In designer: json list of key, value pairs\n"
                '    Example: [["A", "Option 1 Label"], ["B", "Option 2 Label"]]\n'
                "In code: an iterable of key, value pairs"
            ),
        },
    ],
    "weight": [
        {
            "buid": nspygubu.widgets.dockpane,
            "editor": "integernumber",
            "help": _("The weight value for the pane."),
        },
        {
            "buid": nspygubu.widgets.dockwidget,
            "editor": "integernumber",
            "help": _("The weight value of the widget in the pane"),
        },
    ],
    "width": [
        {
            "buid": nspygubu.widgets.AccordionFrame,
            "editor": "dimensionentry",
            "default_value": 200,
        },
        {
            "buid": nspygubu.widgets.hideableframe,
            "editor": "dimensionentry",
            "default_value": 200,
        },
        {
            "buid": nspygubu.forms.ttkwidget.FrameFormBuilder,
            "editor": "dimensionentry",
            "default_value": 200,
        },
        {"buid": nspygubu.widgets.PathChooserButton, "editor": "integernumber"},
        {
            "buid": [nspygubu.widgets.Dialog, nspygubu.builder_old.dialog],
            "editor": "dimensionentry",
            "default_value": 200,
        },
    ],
    "xscrollcommand": {
        "buid": [
            nspygubu.widgets.FilterableTreeview,
            nspygubu.widgets.EditableTreeview,
            nspygubu.builder_old.editabletreeview,
        ],
        "editor": "scrollsetcommandentry",
    },
    "year": {
        "buid": [
            nspygubu.widgets.CalendarView,
            nspygubu.widgets.CalendarFrame,
            nspygubu.builder_old.calendarframe,
        ],
        "editor": "naturalnumber",
    },
    "yscrollcommand": {
        "buid": [
            nspygubu.widgets.FilterableTreeview,
            nspygubu.widgets.EditableTreeview,
            nspygubu.builder_old.editabletreeview,
        ],
        "editor": "scrollsetcommandentry",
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

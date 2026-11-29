import importlib

from pygubu.api.v1 import BuilderLoaderPlugin, IDesignerPlugin
from pygubu.i18n import _

_designer_tab_label = _("tkintertable")  # pylint: disable=invalid-name
_plugin_uid = "tkintertable"  # pylint: disable=invalid-name


class TkintertableLoader(BuilderLoaderPlugin, IDesignerPlugin):
    _module = "pygubu.plugins.tkintertable.table"

    #
    # IPluginBase interface methods
    #
    @classmethod
    def get_uid(cls) -> str:
        """Return plugin unique ID."""
        return "pygubu_tkintertable"

    def do_activate(self) -> bool:
        spec = importlib.util.find_spec("tkintertable")
        return spec is not None

    def get_designer_plugin(self) -> IDesignerPlugin | None:
        return self

    #
    # IBuilderLoaderPlugin interface methods
    #
    def get_module_for(self, identifier: str) -> str:
        return self._module

    def get_all_modules(self):
        return (self._module,)

    def can_load(self, identifier: str) -> bool:
        return identifier.startswith("tkintertable.")

    #
    # IDesignerPlugin interface methods
    #
    def configure_for_preview(self, builder_uid: str, widget):
        """Make widget just display with minimal functionality."""
        if builder_uid.endswith(f"{_plugin_uid}.TableCanvas"):

            def _no_op(_event=None):
                pass

            seqlist = (
                "<Button-1>",
                "<Button-2>",
                "<Button-3>",
                "<Button-4>",
                "<Button-5>",
                "<MouseWheel>",
                "<Double-Button-1>",
                "<Control-Button-1>",
                "<Shift-Button-1>",
                "<B1-Motion>",
            )
            for seq in seqlist:
                widget.bind(seq, _no_op)

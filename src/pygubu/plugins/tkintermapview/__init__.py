import importlib

from pygubu.api.v1 import BuilderLoaderPlugin, IDesignerPlugin
from pygubu.i18n import _

_designer_tab_label = _("TkinterMapView")  # pylint: disable=invalid-name
_plugin_uid = "tkintermapview"  # pylint: disable=invalid-name


class TkinterMapViewLoader(BuilderLoaderPlugin, IDesignerPlugin):
    _module = "pygubu.plugins.tkintermapview.mapview"

    #
    # IPluginBase interface methods
    #
    @classmethod
    def get_uid(cls) -> str:
        """Return plugin unique ID."""
        return "pygubu_tkintermapview"

    def do_activate(self) -> bool:
        spec = importlib.util.find_spec("tkintermapview")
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
        return identifier.startswith("tkintermapview.")

    #
    # IDesignerPlugin interface methods
    #
    def configure_for_preview(self, builder_uid: str, widget):
        """Make widget just display with minimal functionality."""
        if builder_uid.endswith(f"{_plugin_uid}.TkinterMapView"):

            def _no_op(_event=None):
                pass

            seqlist = (
                "<B1-Motion>",
                "<Button-1>",
                "<Button-2>",
                "<Button-3>",
                "<Button-4>",
                "<Button-5>",
                "<ButtonRelease-1>",
                "<MouseWheel>",
            )
            for seq in seqlist:
                widget.canvas.bind(seq, _no_op)
            widget.button_zoom_in.command = _no_op
            widget.button_zoom_out.command = _no_op
